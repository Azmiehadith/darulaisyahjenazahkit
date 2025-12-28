import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Scroll, ChevronDown, ChevronUp } from 'lucide-react';
import axios from 'axios';
import BottomNav from '@/components/BottomNav';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const Prayers = () => {
  const [prayers, setPrayers] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState('semua');
  const [expandedPrayer, setExpandedPrayer] = useState(null);
  const [loading, setLoading] = useState(true);

  const categories = [
    { id: 'semua', name: 'Semua', icon: '📚' },
    { id: 'sakit', name: 'Ketika Sakit', icon: '🤲' },
    { id: 'kematian', name: 'Kematian', icon: '💫' },
    { id: 'jenazah', name: 'Jenazah', icon: '🕊️' },
    { id: 'ziarah', name: 'Ziarah Kubur', icon: '🪦' },
    { id: 'takziah', name: 'Takziah', icon: '🤝' },
  ];

  useEffect(() => {
    fetchPrayers();
  }, [selectedCategory]);

  const fetchPrayers = async () => {
    try {
      setLoading(true);
      const url = selectedCategory === 'semua' 
        ? `${API}/prayers` 
        : `${API}/prayers?category=${selectedCategory}`;
      const response = await axios.get(url);
      setPrayers(response.data);
    } catch (error) {
      console.error('Error fetching prayers:', error);
    } finally {
      setLoading(false);
    }
  };

  const togglePrayer = (id) => {
    setExpandedPrayer(expandedPrayer === id ? null : id);
  };

  return (
    <div className="min-h-screen bg-gray-50 pb-24">
      {/* Header */}
      <div className="bg-gradient-to-br from-cyan-500 to-teal-600 text-white py-8 px-6">
        <div className="max-w-4xl mx-auto">
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
          >
            <div className="flex items-center gap-3 mb-4">
              <Scroll className="w-8 h-8" />
              <h1 className="font-serif text-3xl font-bold">Koleksi Doa</h1>
            </div>
            <p className="text-cyan-100">
              Doa-doa berkaitan kematian dan jenazah
            </p>
          </motion.div>
        </div>
      </div>

      {/* Category Tabs */}
      <div className="bg-white border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-4xl mx-auto px-4 py-4 overflow-x-auto">
          <div className="flex gap-2 min-w-max">
            {categories.map((cat) => (
              <button
                key={cat.id}
                onClick={() => {
                  setSelectedCategory(cat.id);
                  setExpandedPrayer(null);
                }}
                className={`px-4 py-2 rounded-full text-sm font-medium whitespace-nowrap transition-all ${
                  selectedCategory === cat.id
                    ? 'bg-primary text-white shadow-md'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
                data-testid={`category-${cat.id}`}
              >
                {cat.icon} {cat.name}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Prayers List */}
      <div className="max-w-4xl mx-auto px-6 py-8">
        {loading ? (
          <div className="flex items-center justify-center py-12">
            <div className="animate-pulse text-primary">Loading...</div>
          </div>
        ) : prayers.length === 0 ? (
          <div className="text-center py-12 text-gray-500">
            Tiada doa dijumpai untuk kategori ini.
          </div>
        ) : (
          <div className="space-y-4">
            {prayers.map((prayer, index) => (
              <motion.div
                key={prayer.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.05 }}
                className="bg-white rounded-2xl shadow-soft hover:shadow-hover transition-all overflow-hidden"
                data-testid={`prayer-${index}`}
              >
                <button
                  onClick={() => togglePrayer(prayer.id)}
                  className="w-full p-6 text-left flex items-center justify-between"
                >
                  <div className="flex-1">
                    <h3 className="font-serif text-lg font-semibold text-gray-900 mb-1">
                      {prayer.title}
                    </h3>
                    <span className="inline-block px-3 py-1 bg-cyan-100 text-cyan-800 text-xs font-semibold rounded-full">
                      {categories.find(c => c.id === prayer.category)?.name || prayer.category}
                    </span>
                  </div>
                  {expandedPrayer === prayer.id ? (
                    <ChevronUp className="w-5 h-5 text-gray-400" />
                  ) : (
                    <ChevronDown className="w-5 h-5 text-gray-400" />
                  )}
                </button>

                {expandedPrayer === prayer.id && (
                  <motion.div
                    initial={{ height: 0, opacity: 0 }}
                    animate={{ height: 'auto', opacity: 1 }}
                    exit={{ height: 0, opacity: 0 }}
                    className="border-t border-gray-100 p-6 space-y-6"
                  >
                    {/* Arabic Text */}
                    <div className="bg-emerald-50 rounded-xl p-6 border-r-4 border-primary">
                      <p className="arabic-text text-center leading-loose">
                        {prayer.arabic_text}
                      </p>
                    </div>

                    {/* Transliteration */}
                    <div className="bg-blue-50 rounded-xl p-6">
                      <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">
                        Transliterasi
                      </h4>
                      <p className="text-gray-800 italic leading-relaxed">
                        {prayer.transliteration}
                      </p>
                    </div>

                    {/* Translation */}
                    <div className="bg-amber-50 rounded-xl p-6">
                      <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">
                        Terjemahan
                      </h4>
                      <p className="text-gray-800 leading-relaxed">
                        "{prayer.translation}"
                      </p>
                    </div>
                  </motion.div>
                )}
              </motion.div>
            ))}
          </div>
        )}

        {/* Info Section */}
        <motion.div 
          className="mt-8 bg-white rounded-2xl p-6 shadow-sm"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
        >
          <h3 className="font-serif text-lg font-semibold text-gray-900 mb-4">
            Keutamaan Membaca Doa
          </h3>
          <div className="space-y-3 text-sm text-gray-700">
            <p>
              Rasulullah ﷺ bersabda: <em>"Doa adalah senjata orang mukmin, tiang agama, dan cahaya langit dan bumi."</em> (HR. Al-Hakim)
            </p>
            <p className="pt-2 border-t border-gray-200">
              Membaca doa untuk si mati adalah sedekah yang pahalanya sampai kepada mereka. Perbanyakkan membaca Al-Fatihah, istighfar, dan doa-doa yang diajarkan Rasulullah ﷺ.
            </p>
          </div>
        </motion.div>
      </div>

      <BottomNav />
    </div>
  );
};

export default Prayers;
