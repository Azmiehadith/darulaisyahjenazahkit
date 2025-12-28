from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
import uuid
from datetime import datetime, timezone
from emergentintegrations.llm.chat import LlmChat, UserMessage
import sys

ROOT_DIR = Path(__file__).parent
sys.path.append(str(ROOT_DIR))
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app
app = FastAPI()
api_router = APIRouter(prefix="/api")

# ============= MODELS =============

class Guide(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    category: str
    step_number: int
    content: str
    arabic_text: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Heir(BaseModel):
    name: str
    relationship: str
    is_alive: bool = True

class InheritanceCalculation(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    total_estate: float
    heirs: List[Heir]
    results: Dict[str, Any]
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Location(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    type: str  # "masjid" or "cemetery"
    address: str
    latitude: float
    longitude: float
    phone: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ChatMessage(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    session_id: str
    role: str  # "user" or "assistant"
    message: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Prayer(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    arabic_text: str
    transliteration: str
    translation: str
    category: str

# Request Models
class GuideCreate(BaseModel):
    title: str
    category: str
    step_number: int
    content: str
    arabic_text: Optional[str] = None

class InheritanceRequest(BaseModel):
    total_estate: float
    heirs: List[Heir]

class LocationSearch(BaseModel):
    latitude: float
    longitude: float
    type: str

class ChatRequest(BaseModel):
    session_id: str
    message: str

class LocationCreate(BaseModel):
    name: str
    type: str
    address: str
    latitude: float
    longitude: float
    phone: Optional[str] = None

class PrayerCreate(BaseModel):
    title: str
    arabic_text: str
    transliteration: str
    translation: str
    category: str

# ============= ROUTES =============

@api_router.get("/")
async def root():
    return {"message": "JenazahkuSunnah API", "version": "1.0.0"}

# ========== PANDUAN JENAZAH ==========
@api_router.get("/guides", response_model=List[Guide])
async def get_guides(category: Optional[str] = None):
    """Get all guides or filter by category"""
    query = {} if not category else {"category": category}
    guides = await db.guides.find(query, {"_id": 0}).sort("step_number", 1).to_list(100)
    for guide in guides:
        if isinstance(guide.get('created_at'), str):
            guide['created_at'] = datetime.fromisoformat(guide['created_at'])
    return guides

@api_router.get("/guides/{guide_id}", response_model=Guide)
async def get_guide(guide_id: str):
    """Get specific guide by ID"""
    guide = await db.guides.find_one({"id": guide_id}, {"_id": 0})
    if not guide:
        raise HTTPException(status_code=404, detail="Guide not found")
    if isinstance(guide.get('created_at'), str):
        guide['created_at'] = datetime.fromisoformat(guide['created_at'])
    return guide

@api_router.post("/guides", response_model=Guide)
async def create_guide(guide_input: GuideCreate):
    """Create new guide"""
    guide = Guide(**guide_input.model_dump())
    doc = guide.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.guides.insert_one(doc)
    return guide

# ========== KALKULATOR WARIS ==========
def calculate_inheritance(total_estate: float, heirs: List[Heir]) -> Dict[str, Any]:
    """Calculate inheritance according to Islamic law (simplified)"""
    shares = {}
    remaining = total_estate
    
    # Simplified calculation - basic Faraid rules
    # Count heirs by relationship
    relationships = {}
    for heir in heirs:
        if heir.is_alive:
            rel = heir.relationship.lower()
            if rel not in relationships:
                relationships[rel] = []
            relationships[rel].append(heir.name)
    
    # Distribute shares (simplified version)
    # Spouse
    if 'isteri' in relationships or 'suami' in relationships:
        spouse_key = 'isteri' if 'isteri' in relationships else 'suami'
        has_children = 'anak lelaki' in relationships or 'anak perempuan' in relationships
        spouse_share = total_estate * (1/8 if has_children else 1/4)
        for spouse in relationships[spouse_key]:
            shares[spouse] = spouse_share / len(relationships[spouse_key])
        remaining -= spouse_share
    
    # Children - sons get double of daughters
    sons = relationships.get('anak lelaki', [])
    daughters = relationships.get('anak perempuan', [])
    
    if sons or daughters:
        total_parts = len(sons) * 2 + len(daughters)
        part_value = remaining / total_parts
        
        for son in sons:
            shares[son] = part_value * 2
        for daughter in daughters:
            shares[daughter] = part_value
        remaining = 0
    
    # Parents
    elif 'bapa' in relationships or 'ibu' in relationships:
        if 'bapa' in relationships:
            father_share = remaining * (2/3)
            for father in relationships['bapa']:
                shares[father] = father_share / len(relationships['bapa'])
            remaining -= father_share
        
        if 'ibu' in relationships:
            for mother in relationships['ibu']:
                shares[mother] = remaining / len(relationships['ibu'])
            remaining = 0
    
    return {
        "total_estate": total_estate,
        "shares": shares,
        "remaining": remaining,
        "note": "Ini adalah pengiraan ringkas. Sila rujuk pakar untuk situasi kompleks."
    }

@api_router.post("/inheritance/calculate")
async def calculate_inheritance_api(request: InheritanceRequest):
    """Calculate inheritance distribution"""
    results = calculate_inheritance(request.total_estate, request.heirs)
    
    # Save calculation
    calculation = InheritanceCalculation(
        total_estate=request.total_estate,
        heirs=request.heirs,
        results=results
    )
    doc = calculation.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.inheritance_calculations.insert_one(doc)
    
    return results

@api_router.get("/inheritance/history", response_model=List[InheritanceCalculation])
async def get_inheritance_history():
    """Get calculation history"""
    calculations = await db.inheritance_calculations.find({}, {"_id": 0}).sort("created_at", -1).to_list(50)
    for calc in calculations:
        if isinstance(calc.get('created_at'), str):
            calc['created_at'] = datetime.fromisoformat(calc['created_at'])
    return calculations

# ========== LOKASI MASJID & KUBUR ==========
@api_router.post("/locations/search", response_model=List[Location])
async def search_locations(search: LocationSearch):
    """Search nearby locations"""
    # For MVP, return all locations of specified type
    # In production, implement geospatial query
    query = {"type": search.type}
    locations = await db.locations.find(query, {"_id": 0}).to_list(50)
    for loc in locations:
        if isinstance(loc.get('created_at'), str):
            loc['created_at'] = datetime.fromisoformat(loc['created_at'])
    return locations

@api_router.get("/locations", response_model=List[Location])
async def get_all_locations(type: Optional[str] = None):
    """Get all locations or filter by type"""
    query = {} if not type else {"type": type}
    locations = await db.locations.find(query, {"_id": 0}).to_list(100)
    for loc in locations:
        if isinstance(loc.get('created_at'), str):
            loc['created_at'] = datetime.fromisoformat(loc['created_at'])
    return locations

@api_router.post("/locations", response_model=Location)
async def create_location(location_input: LocationCreate):
    """Add new location"""
    location = Location(**location_input.model_dump())
    doc = location.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.locations.insert_one(doc)
    return location

# ========== AI CHATBOT ==========
EMERGENT_LLM_KEY = os.environ.get('EMERGENT_LLM_KEY', '')

@api_router.post("/chat")
async def chat_with_ai(request: ChatRequest):
    """Chat with AI assistant about jenazah"""
    try:
        # Save user message
        user_msg = ChatMessage(
            session_id=request.session_id,
            role="user",
            message=request.message
        )
        doc = user_msg.model_dump()
        doc['timestamp'] = doc['timestamp'].isoformat()
        await db.chat_messages.insert_one(doc)
        
        # Get chat history for context (last 10 messages)
        history = await db.chat_messages.find(
            {"session_id": request.session_id},
            {"_id": 0}
        ).sort("timestamp", -1).limit(10).to_list(10)
        history.reverse()
        
        # Initialize LLM chat
        system_message = """Anda adalah pembantu AI yang pakar dalam hal jenazah mengikut Islam.
Anda membantu menjawab soalan tentang:
- Cara memandikan jenazah
- Solat jenazah
- Pengebumian mengikut sunnah
- Hukum hakam berkaitan jenazah
- Pengiraan waris (faraid)
- Doa-doa untuk si mati

Jawab dengan penuh kasih sayang, hormat, dan berdasarkan Al-Quran dan Sunnah.
Gunakan Bahasa Melayu yang mudah difahami."""
        
        chat = LlmChat(
            api_key=EMERGENT_LLM_KEY,
            session_id=request.session_id,
            system_message=system_message
        ).with_model("gemini", "gemini-3-flash-preview")
        
        # Send message
        user_message = UserMessage(text=request.message)
        response = await chat.send_message(user_message)
        
        # Save assistant response
        assistant_msg = ChatMessage(
            session_id=request.session_id,
            role="assistant",
            message=response
        )
        doc = assistant_msg.model_dump()
        doc['timestamp'] = doc['timestamp'].isoformat()
        await db.chat_messages.insert_one(doc)
        
        return {"response": response, "session_id": request.session_id}
        
    except Exception as e:
        logging.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

@api_router.get("/chat/history/{session_id}", response_model=List[ChatMessage])
async def get_chat_history(session_id: str):
    """Get chat history for a session"""
    messages = await db.chat_messages.find(
        {"session_id": session_id},
        {"_id": 0}
    ).sort("timestamp", 1).to_list(100)
    for msg in messages:
        if isinstance(msg.get('timestamp'), str):
            msg['timestamp'] = datetime.fromisoformat(msg['timestamp'])
    return messages

# ========== DOA-DOA ==========
@api_router.get("/prayers", response_model=List[Prayer])
async def get_prayers(category: Optional[str] = None):
    """Get all prayers or filter by category"""
    query = {} if not category else {"category": category}
    prayers = await db.prayers.find(query, {"_id": 0}).to_list(100)
    return prayers

@api_router.post("/prayers", response_model=Prayer)
async def create_prayer(prayer_input: PrayerCreate):
    """Add new prayer"""
    prayer = Prayer(**prayer_input.model_dump())
    doc = prayer.model_dump()
    await db.prayers.insert_one(doc)
    return prayer

# ========== SEED DATA ==========
@api_router.post("/seed/comprehensive")
async def seed_comprehensive_database():
    """Seed database with comprehensive data including mazhab comparisons"""
    try:
        from seed_data import get_comprehensive_guides, get_comprehensive_prayers, get_malaysia_locations
        
        # Clear existing data
        await db.guides.delete_many({})
        await db.locations.delete_many({})
        await db.prayers.delete_many({})
        
        # Get comprehensive data
        guides_data = get_comprehensive_guides()
        prayers_data = get_comprehensive_prayers()
        locations_data = get_malaysia_locations()
        
        # Insert data
        await db.guides.insert_many(guides_data)
        await db.prayers.insert_many(prayers_data)
        await db.locations.insert_many(locations_data)
        
        return {
            "message": "Database seeded with comprehensive data successfully",
            "guides": len(guides_data),
            "prayers": len(prayers_data),
            "locations": len(locations_data)
        }
    
    except Exception as e:
        logging.error(f"Seed error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/seed")
async def seed_database():
    """Quick seed for basic testing"""
    return await seed_comprehensive_database()
            {
                "id": str(uuid.uuid4()),
                "title": "Tanda-Tanda Hampir Meninggal",
                "category": "sebelum_kematian",
                "step_number": 1,
                "content": """Apabila seseorang menunjukkan tanda-tanda hampir meninggal dunia, ada beberapa perkara yang perlu dilakukan:

1. TALQIN KALIMAH SYAHADAH
   - Dekatkan telinga si sakit dan bacakan kalimah syahadah dengan lembut
   - Jangan paksa atau suruh menyebut, cukup dengan membacakan
   - Ulang beberapa kali dengan nada yang menenangkan
   
2. MEMUDAHKAN SI SAKIT
   - Longgarkan pakaian yang ketat
   - Hadapkan ke arah kiblat jika boleh (terlentang dengan kepala agak tinggi)
   - Pastikan bilik sejuk dan bersih
   
3. BACAAN AL-QURAN
   - Bacakan Surah Yasin dengan bacaan yang khusyuk
   - Boleh juga Surah Ar-Ra'd
   - Bacaan lain yang memudahkan rohnya keluar""",
                "arabic_text": "لَا إِلَٰهَ إِلَّا ٱللَّٰهُ",
                "translation": "Tiada tuhan melainkan Allah",
                "dalil": """Hadis Rasulullah SAW: "Talqinkanlah kepada orang yang hampir mati kalimah La ilaha illallah" (HR. Muslim)

Surah Yasin: Rasulullah SAW bersabda: "Bacakanlah Yasin kepada orang-orang yang hampir mati" (HR. Abu Daud & Ibn Majah)""",
                "mazhab_comparison": [
                    {
                        "mazhab": "syafie",
                        "pendapat": "Sunat mentalqinkan kepada si sakit dengan bacaan yang lembut. Tidak boleh memaksa atau menyuruh si sakit menyebut. Cukup dengan membacakan di sisinya."
                    },
                    {
                        "mazhab": "hanafi",
                        "pendapat": "Sunat mentalqinkan kalimah syahadah. Jika si sakit sudah menyebut sekali, tidak perlu diulang melainkan jika dia bercakap perkara lain selepas itu."
                    },
                    {
                        "mazhab": "maliki",
                        "pendapat": "Disunatkan mentalqinkan dengan syarat tidak menyusahkan si sakit. Jika talqin menyebabkan si sakit resah, maka ditinggalkan."
                    },
                    {
                        "mazhab": "hanbali",
                        "pendapat": "Wajib mentalqinkan kalimah syahadah kepada orang yang hampir mati jika dia mampu. Talqin dilakukan dengan cara yang lembut dan penuh kasih sayang."
                    }
                ],
                "notes": "Talqin hendaklah dilakukan dengan penuh kasih sayang dan tidak memaksa. Tujuannya untuk mengingatkan si sakit kepada Allah SWT.",
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Apabila Seseorang Hampir Meninggal",
                "category": "sebelum_kematian",
                "step_number": 1,
                "content": "Dekatkan si sakit kepada arah kiblat jika boleh. Talqinkan kalimah syahadah dengan lembut. Bacakan Surah Yasin jika mampu.",
                "arabic_text": "لَا إِلَٰهَ إِلَّا ٱللَّٰهُ",
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Selepas Kematian",
                "category": "selepas_kematian",
                "step_number": 2,
                "content": "Tutup mata si mati dengan lembut. Luruskan anggota badan. Tutup dengan kain putih. Segerakan urusan jenazah.",
                "arabic_text": "إِنَّا لِلَّٰهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ",
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Memandikan Jenazah",
                "category": "memandikan",
                "step_number": 3,
                "content": "Letakkan jenazah di tempat yang suci. Tutup aurat. Basuh dengan air bersih bermula dari sebelah kanan. Mandikan ganjil (3x, 5x, atau 7x). Gunakan sabun atau daun bidara.",
                "arabic_text": None,
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Mengafankan Jenazah",
                "category": "mengafan",
                "step_number": 4,
                "content": "Gunakan kain kafan putih yang bersih. Untuk lelaki: 3 helai kain. Untuk perempuan: 5 helai kain. Ikat pada bahagian kepala dan kaki.",
                "arabic_text": None,
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Solat Jenazah",
                "category": "solat_jenazah",
                "step_number": 5,
                "content": "4 takbir tanpa rukuk dan sujud. Selepas takbir pertama: Al-Fatihah. Takbir kedua: Selawat. Takbir ketiga: Doa untuk si mati. Takbir keempat: Doa dan salam.",
                "arabic_text": "اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ",
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Pengebumian",
                "category": "pengebumian",
                "step_number": 6,
                "content": "Gali lubang lahad menghadap kiblat. Letakkan jenazah mengiring ke kanan menghadap kiblat. Buka ikatan kafan di kepala dan kaki. Tutup dengan papan, kemudian tanah. Bacakan talqin.",
                "arabic_text": "مِنْهَا خَلَقْنَاكُمْ وَفِيهَا نُعِيدُكُمْ",
                "created_at": datetime.now(timezone.utc).isoformat()
            }
        ]
        await db.guides.insert_many(guides_data)
        
        # Seed sample locations (Malaysia)
        locations_data = [
            {
                "id": str(uuid.uuid4()),
                "name": "Masjid Negara",
                "type": "masjid",
                "address": "Jalan Perdana, Kuala Lumpur",
                "latitude": 3.1412,
                "longitude": 101.6917,
                "phone": "03-26937784",
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "name": "Masjid Wilayah Persekutuan",
                "type": "masjid",
                "address": "Jalan Duta, Kuala Lumpur",
                "latitude": 3.1728,
                "longitude": 101.6564,
                "phone": "03-62010600",
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "name": "Tanah Perkuburan Islam Jalan Loke Yew",
                "type": "cemetery",
                "address": "Jalan Loke Yew, Kuala Lumpur",
                "latitude": 3.1340,
                "longitude": 101.7130,
                "phone": None,
                "created_at": datetime.now(timezone.utc).isoformat()
            },
            {
                "id": str(uuid.uuid4()),
                "name": "Tanah Perkuburan Islam Sungai Besi",
                "type": "cemetery",
                "address": "Sungai Besi, Kuala Lumpur",
                "latitude": 3.0738,
                "longitude": 101.7002,
                "phone": None,
                "created_at": datetime.now(timezone.utc).isoformat()
            }
        ]
        await db.locations.insert_many(locations_data)
        
        # Seed prayers
        prayers_data = [
            {
                "id": str(uuid.uuid4()),
                "title": "Doa Ketika Orang Sakit",
                "arabic_text": "اللَّهُمَّ رَبَّ النَّاسِ، أَذْهِبِ الْبَأْسَ، اشْفِ أَنْتَ الشَّافِي، لَا شِفَاءَ إِلَّا شِفَاؤُكَ، شِفَاءً لَا يُغَادِرُ سَقَمًا",
                "transliteration": "Allahumma Rabban-nas, adz-hibil-ba's, isyfi antaasy-syafi, la syifa'a illa syifa'uk, syifa'an la yughadiru saqama",
                "translation": "Ya Allah, Tuhan sekalian manusia, hilangkanlah penyakit, sembuhkanlah, Engkaulah Yang Maha Menyembuhkan, tidak ada kesembuhan melainkan kesembuhan dari-Mu, kesembuhan yang tidak meninggalkan penyakit.",
                "category": "sakit"
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Doa Apabila Orang Meninggal",
                "arabic_text": "إِنَّا لِلَّٰهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ، اللَّهُمَّ أْجُرْنِي فِي مُصِيبَتِي وَأَخْلِفْ لِي خَيْرًا مِنْهَا",
                "transliteration": "Inna lillahi wa inna ilaihi raji'un, Allahumma ujurni fi musibati wa akhlif li khairan minha",
                "translation": "Sesungguhnya kami adalah milik Allah dan kepada-Nya kami kembali. Ya Allah, berilah aku pahala dalam musibahku ini dan gantikanlah untukku yang lebih baik darinya.",
                "category": "kematian"
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Doa Untuk Si Mati",
                "arabic_text": "اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ وَعَافِهِ وَاعْفُ عَنْهُ وَأَكْرِمْ نُزُلَهُ وَوَسِّعْ مُدْخَلَهُ وَاغْسِلْهُ بِالْمَاءِ وَالثَّلْجِ وَالْبَرَدِ",
                "transliteration": "Allahummaghfir lahu warhamhu wa 'afihi wa'fu 'anhu wa akrim nuzulahu wa wassi' mudkhalahu waghsilhu bil-ma'i wath-thalji wal-barad",
                "translation": "Ya Allah, ampunilah dia, rahmatilah dia, sihatkanlah dia, maafkanlah dia, muliakanlah tempatnya, lapangkanlah kuburnya, dan mandikanlah dia dengan air, salji dan embun.",
                "category": "jenazah"
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Doa Ziarah Kubur",
                "arabic_text": "السَّلَامُ عَلَيْكُمْ دَارَ قَوْمٍ مُؤْمِنِينَ، وَإِنَّا إِنْ شَاءَ اللَّهُ بِكُمْ لَاحِقُونَ، نَسْأَلُ اللَّهَ لَنَا وَلَكُمُ الْعَافِيَةَ",
                "transliteration": "Assalamu 'alaikum dara qaumin mu'minin, wa inna in sya'Allahu bikum lahiqun, nas-alullaha lana wa lakumul 'afiyah",
                "translation": "Salam sejahtera ke atas kamu penghuni kubur dari kalangan orang-orang mukmin. Dan sesungguhnya kami insya Allah akan menyusul kamu. Kami mohon kepada Allah keselamatan untuk kami dan untuk kamu.",
                "category": "ziarah"
            }
        ]
        await db.prayers.insert_many(prayers_data)
        
        return {"message": "Database seeded successfully", "guides": len(guides_data), "locations": len(locations_data), "prayers": len(prayers_data)}
    
    except Exception as e:
        logging.error(f"Seed error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Include router
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()