import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { BookOpen, Calculator, MapPin, MessageCircle, Compass, Scroll } from 'lucide-react';

const LandingPage = () => {
  const navigate = useNavigate();

  const features = [
    {
      icon: <BookOpen className="w-8 h-8" />,
      title: "Panduan Jenazah",
      description: "Panduan lengkap mengikut sunnah",
      path: "/panduan"
    },
    {
      icon: <Calculator className="w-8 h-8" />,
      title: "Kalkulator Waris",
      description: "Pengiraan faraid yang tepat",
      path: "/kalkulator"
    },
    {
      icon: <MapPin className="w-8 h-8" />,
      title: "Pencari Lokasi",
      description: "Masjid & tanah perkuburan",
      path: "/lokasi"
    },
    {
      icon: <MessageCircle className="w-8 h-8" />,
      title: "AI Chatbot",
      description: "Tanya soalan tentang jenazah",
      path: "/chat"
    },
    {
      icon: <Compass className="w-8 h-8" />,
      title: "Panduan Kiblat",
      description: "Arah kiblat untuk solat",
      path: "/kiblat"
    },
    {
      icon: <Scroll className="w-8 h-8" />,
      title: "Koleksi Doa",
      description: "Doa-doa jenazah",
      path: "/doa"
    }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-b from-emerald-50 to-white">
      {/* Hero Section */}
      <div 
        className="relative h-screen flex items-center justify-center overflow-hidden"
        style={{
          backgroundImage: 'url(https://images.unsplash.com/photo-1759164316773-347b41b0e7d2?crop=entropy&cs=srgb&fm=jpg&q=85)',
          backgroundSize: 'cover',
          backgroundPosition: 'center'
        }}
      >
        <div className="absolute inset-0 bg-gradient-to-b from-emerald-900/70 to-emerald-950/90"></div>
        
        <motion.div 
          className="relative z-10 text-center px-6 max-w-4xl"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
        >
          <h1 className="font-serif text-4xl md:text-6xl font-bold text-white mb-6 tracking-tight">
            JenazahkuSunnah
          </h1>
          <p className="text-lg md:text-xl text-emerald-100 mb-8 leading-relaxed">
            Panduan lengkap pengurusan jenazah mengikut Al-Quran dan Sunnah
          </p>
          <p className="text-sm md:text-base text-emerald-200 mb-12 italic">
            "Sesungguhnya kami adalah milik Allah dan kepada-Nya kami kembali"
          </p>
          
          <motion.button
            onClick={() => navigate('/dashboard')}
            className="bg-white text-primary hover:bg-emerald-50 px-12 py-6 rounded-full text-lg font-semibold shadow-lg hover:shadow-xl transition-all duration-300"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            data-testid="mulakan-btn"
          >
            Mulakan
          </motion.button>
        </motion.div>
        
        {/* Scroll indicator */}
        <motion.div 
          className="absolute bottom-10 left-1/2 transform -translate-x-1/2"
          animate={{ y: [0, 10, 0] }}
          transition={{ duration: 2, repeat: Infinity }}
        >
          <div className="w-6 h-10 border-2 border-white/50 rounded-full flex justify-center">
            <div className="w-1 h-2 bg-white/50 rounded-full mt-2"></div>
          </div>
        </motion.div>
      </div>

      {/* Features Section */}
      <div className="py-24 px-6">
        <div className="max-w-7xl mx-auto">
          <motion.div 
            className="text-center mb-16"
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            <h2 className="font-serif text-3xl md:text-4xl font-semibold text-gray-900 mb-4">
              Ciri-Ciri Utama
            </h2>
            <p className="text-gray-600 max-w-2xl mx-auto">
              Akses kepada panduan lengkap dan alatan yang membantu anda dalam situasi kehilangan
            </p>
          </motion.div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {features.map((feature, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: index * 0.1 }}
                onClick={() => navigate(feature.path)}
                className="bg-white rounded-2xl p-8 shadow-soft hover:shadow-hover transition-all duration-300 cursor-pointer card-hover border border-emerald-100/50"
                data-testid={`feature-${index}`}
              >
                <div className="w-16 h-16 bg-emerald-50 rounded-full flex items-center justify-center text-primary mb-6">
                  {feature.icon}
                </div>
                <h3 className="font-serif text-xl font-semibold text-gray-900 mb-3">
                  {feature.title}
                </h3>
                <p className="text-gray-600 leading-relaxed">
                  {feature.description}
                </p>
              </motion.div>
            ))}
          </div>
        </div>
      </div>

      {/* About Section */}
      <div className="bg-emerald-50 py-24 px-6">
        <div className="max-w-4xl mx-auto text-center">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            <h2 className="font-serif text-3xl md:text-4xl font-semibold text-gray-900 mb-6">
              Mengapa JenazahkuSunnah?
            </h2>
            <p className="text-gray-700 leading-relaxed mb-8">
              Kami memahami kesukaran dan kekeliruan yang dihadapi ketika menghadapi kematian ahli keluarga. 
              JenazahkuSunnah hadir untuk membimbing anda dengan panduan yang sahih, mudah difahami, 
              dan selari dengan ajaran Islam yang mulia.
            </p>
            <p className="text-gray-600 italic">
              Semua panduan disediakan berdasarkan Al-Quran, Hadis sahih, dan pendapat ulama muktabar.
            </p>
          </motion.div>
        </div>
      </div>

      {/* CTA Section */}
      <div className="py-24 px-6">
        <motion.div 
          className="max-w-4xl mx-auto text-center bg-primary rounded-3xl p-12 shadow-xl"
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
        >
          <h2 className="font-serif text-3xl md:text-4xl font-semibold text-white mb-6">
            Bersedia untuk memulakan?
          </h2>
          <p className="text-emerald-100 mb-8 leading-relaxed">
            Akses panduan lengkap dan semua ciri sekarang
          </p>
          <motion.button
            onClick={() => navigate('/dashboard')}
            className="bg-white text-primary hover:bg-emerald-50 px-12 py-6 rounded-full text-lg font-semibold shadow-lg hover:shadow-xl transition-all duration-300"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            data-testid="cta-dashboard-btn"
          >
            Ke Dashboard
          </motion.button>
        </motion.div>
      </div>

      {/* Footer */}
      <footer className="bg-gray-900 text-gray-400 py-12 px-6">
        <div className="max-w-7xl mx-auto text-center">
          <p className="mb-2 text-white font-serif text-xl">JenazahkuSunnah</p>
          <p className="text-sm">
            Panduan jenazah mengikut sunnah • © 2025
          </p>
          <p className="text-xs mt-4">
            Disclaimer: Panduan ini adalah rujukan am. Sila rujuk ulama untuk kes khusus.
          </p>
        </div>
      </footer>
    </div>
  );
};

export default LandingPage;