import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { ChevronRight, BookOpen, Info } from 'lucide-react';
import axios from 'axios';
import BottomNav from '@/components/BottomNav';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const GuidePage = () => {
  const [guides, setGuides] = useState([]);
  const [selectedGuide, setSelectedGuide] = useState(null);
  const [loading, setLoading] = useState(true);
  const [selectedMazhab, setSelectedMazhab] = useState('semua');

  const categories = [
    { id: 'semua', name: 'Semua', icon: '📚' },
    { id: 'sebelum_kematian', name: 'Sebelum Kematian', icon: '🤲' },
    { id: 'selepas_kematian', name: 'Selepas Kematian', icon: '💫' },
    { id: 'memandikan', name: 'Memandikan', icon: '💧' },
    { id: 'mengafan', name: 'Mengafan', icon: '🧵' },
    { id: 'solat_jenazah', name: 'Solat Jenazah', icon: '🤲' },
    { id: 'pengebumian', name: 'Pengebumian', icon: '🪦' },
  ];

  const [selectedCategory, setSelectedCategory] = useState('semua');

  const mazhabInfo = [
    { id: 'syafie', name: 'Syafi\'i', color: 'bg-green-100 text-green-800', icon: '🟢' },
    { id: 'hanafi', name: 'Hanafi', color: 'bg-blue-100 text-blue-800', icon: '🔵' },
    { id: 'maliki', name: 'Maliki', color: 'bg-purple-100 text-purple-800', icon: '🟣' },
    { id: 'hanbali', name: 'Hanbali', color: 'bg-orange-100 text-orange-800', icon: '🟠' },
  ];

  useEffect(() => {
    fetchGuides();
  }, [selectedCategory]);

  const fetchGuides = async () => {
    try {
      setLoading(true);
      const url = selectedCategory === 'semua' 
        ? `${API}/guides` 
        : `${API}/guides?category=${selectedCategory}`;
      const response = await axios.get(url);
      setGuides(response.data);
    } catch (error) {
      console.error('Error fetching guides:', error);
    } finally {
      setLoading(false);
    }
  };

  const filteredGuides = selectedMazhab === 'semua' 
    ? guides 
    : guides.filter(g => !g.mazhab_specific || g.mazhab_specific === selectedMazhab);

  return (
    <div className="min-h-screen bg-gray-50 pb-24">
      {/* Header */}
      <div className="bg-primary text-white py-8 px-6">
        <div className="max-w-4xl mx-auto">
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
          >
            <div className="flex items-center gap-3 mb-4">
              <BookOpen className="w-8 h-8" />
              <h1 className="font-serif text-3xl font-bold">Panduan Jenazah</h1>
            </div>
            <p className="text-emerald-100">
              Panduan lengkap mengikut Al-Quran, Hadis & Ijmak Ulama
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
                  setSelectedGuide(null);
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

      {/* Mazhab Filter */}
      <div className="max-w-4xl mx-auto px-6 py-4">
        <div className="bg-white rounded-xl p-4 shadow-sm">
          <p className="text-sm font-semibold text-gray-700 mb-3">Filter Mazhab:</p>
          <div className="flex flex-wrap gap-2">
            <button
              onClick={() => setSelectedMazhab('semua')}
              className={`px-4 py-2 rounded-full text-sm font-medium ${
                selectedMazhab === 'semua'
                  ? 'bg-gray-900 text-white'
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
              data-testid="mazhab-semua"
            >
              Semua Mazhab
            </button>
            {mazhabInfo.map((mazhab) => (
              <button
                key={mazhab.id}
                onClick={() => setSelectedMazhab(mazhab.id)}
                className={`px-4 py-2 rounded-full text-sm font-medium ${
                  selectedMazhab === mazhab.id
                    ? mazhab.color
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
                data-testid={`mazhab-${mazhab.id}`}
              >
                {mazhab.icon} {mazhab.name}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-4xl mx-auto px-6 py-4">
        {loading ? (
          <div className="flex items-center justify-center py-12">
            <div className="animate-pulse text-primary">Loading...</div>
          </div>
        ) : selectedGuide ? (
          // Detail View
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            className="space-y-6"
          >
            <button
              onClick={() => setSelectedGuide(null)}
              className="text-primary hover:text-primary/80 font-medium flex items-center gap-2"
              data-testid="back-to-list-btn"
            >
              ← Kembali ke senarai
            </button>

            <div className="bg-white rounded-2xl p-8 shadow-soft">
              <div className="flex items-start gap-4 mb-6">
                <div className="w-12 h-12 bg-primary/10 rounded-full flex items-center justify-center text-2xl flex-shrink-0">
                  {selectedGuide.step_number}
                </div>
                <div className="flex-1">
                  <h2 className="font-serif text-2xl font-bold text-gray-900 mb-2">
                    {selectedGuide.title}
                  </h2>
                  {selectedGuide.mazhab_specific && (
                    <span className={`inline-block px-3 py-1 rounded-full text-xs font-semibold ${
                      mazhabInfo.find(m => m.id === selectedGuide.mazhab_specific)?.color || 'bg-gray-100'
                    }`}>
                      {mazhabInfo.find(m => m.id === selectedGuide.mazhab_specific)?.name}
                    </span>
                  )}
                </div>
              </div>

              {selectedGuide.arabic_text && (
                <div className="bg-emerald-50 rounded-xl p-6 mb-6 border-l-4 border-primary">
                  <p className="arabic-text text-center mb-4">
                    {selectedGuide.arabic_text}
                  </p>
                  {selectedGuide.translation && (
                    <p className="text-sm text-gray-600 italic text-center">
                      "{selectedGuide.translation}"
                    </p>
                  )}
                </div>
              )}

              <div className="prose max-w-none">
                <p className="text-gray-700 leading-relaxed whitespace-pre-line">
                  {selectedGuide.content}
                </p>
              </div>

              {selectedGuide.dalil && (
                <div className="mt-6 bg-amber-50 rounded-xl p-6">
                  <h3 className="font-semibold text-gray-900 mb-3 flex items-center gap-2">
                    <BookOpen className="w-5 h-5 text-amber-600" />
                    Dalil
                  </h3>
                  <p className="text-sm text-gray-700 leading-relaxed whitespace-pre-line">
                    {selectedGuide.dalil}
                  </p>
                </div>
              )}

              {selectedGuide.mazhab_comparison && (
                <div className="mt-6 bg-blue-50 rounded-xl p-6">
                  <h3 className="font-semibold text-gray-900 mb-4 flex items-center gap-2">
                    <Info className="w-5 h-5 text-blue-600" />
                    Perbandingan Mazhab
                  </h3>
                  <div className="space-y-4">
                    {selectedGuide.mazhab_comparison.map((comp, idx) => (
                      <div key={idx} className="bg-white rounded-lg p-4">
                        <div className="flex items-center gap-2 mb-2">
                          <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
                            mazhabInfo.find(m => m.id === comp.mazhab)?.color || 'bg-gray-100'
                          }`}>
                            {mazhabInfo.find(m => m.id === comp.mazhab)?.name}
                          </span>
                        </div>
                        <p className="text-sm text-gray-700 leading-relaxed">
                          {comp.pendapat}
                        </p>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {selectedGuide.notes && (
                <div className="mt-6 bg-yellow-50 border-l-4 border-yellow-400 p-4">
                  <p className="text-sm text-yellow-800">
                    <strong>Catatan:</strong> {selectedGuide.notes}
                  </p>
                </div>
              )}
            </div>
          </motion.div>
        ) : (
          // List View
          <div className="space-y-4">
            {filteredGuides.length === 0 ? (
              <div className="text-center py-12 text-gray-500">
                Tiada panduan dijumpai untuk kategori ini.
              </div>
            ) : (
              filteredGuides.map((guide, index) => (
                <motion.div
                  key={guide.id}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: index * 0.05 }}
                  onClick={() => setSelectedGuide(guide)}
                  className="bg-white rounded-xl p-6 shadow-soft hover:shadow-hover transition-all duration-300 cursor-pointer card-hover"
                  data-testid={`guide-${index}`}
                >
                  <div className="flex items-start gap-4">
                    <div className="w-10 h-10 bg-primary/10 rounded-full flex items-center justify-center text-primary font-bold flex-shrink-0">
                      {guide.step_number}
                    </div>
                    <div className="flex-1">
                      <h3 className="font-serif text-lg font-semibold text-gray-900 mb-2">
                        {guide.title}
                      </h3>
                      <p className="text-sm text-gray-600 line-clamp-2">
                        {guide.content.substring(0, 150)}...
                      </p>
                      {guide.mazhab_specific && (
                        <span className={`inline-block mt-2 px-3 py-1 rounded-full text-xs font-semibold ${
                          mazhabInfo.find(m => m.id === guide.mazhab_specific)?.color || 'bg-gray-100'
                        }`}>
                          {mazhabInfo.find(m => m.id === guide.mazhab_specific)?.name}
                        </span>
                      )}
                    </div>
                    <ChevronRight className="w-5 h-5 text-gray-400 flex-shrink-0" />
                  </div>
                </motion.div>
              ))
            )}
          </div>
        )}
      </div>

      <BottomNav />
    </div>
  );
};

export default GuidePage;