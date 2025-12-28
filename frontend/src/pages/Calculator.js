import { useState } from 'react';
import { motion } from 'framer-motion';
import { Calculator as CalcIcon, Plus, Trash2, Info } from 'lucide-react';
import axios from 'axios';
import BottomNav from '@/components/BottomNav';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const Calculator = () => {
  const [totalEstate, setTotalEstate] = useState('');
  const [heirs, setHeirs] = useState([]);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const relationshipOptions = [
    { value: 'suami', label: 'Suami' },
    { value: 'isteri', label: 'Isteri' },
    { value: 'anak lelaki', label: 'Anak Lelaki' },
    { value: 'anak perempuan', label: 'Anak Perempuan' },
    { value: 'bapa', label: 'Bapa' },
    { value: 'ibu', label: 'Ibu' },
    { value: 'datuk', label: 'Datuk' },
    { value: 'nenek', label: 'Nenek' },
    { value: 'saudara lelaki', label: 'Saudara Lelaki' },
    { value: 'saudara perempuan', label: 'Saudara Perempuan' },
    { value: 'cucu lelaki', label: 'Cucu Lelaki' },
    { value: 'cucu perempuan', label: 'Cucu Perempuan' },
  ];

  const addHeir = () => {
    setHeirs([...heirs, { name: '', relationship: '', is_alive: true }]);
  };

  const removeHeir = (index) => {
    setHeirs(heirs.filter((_, i) => i !== index));
  };

  const updateHeir = (index, field, value) => {
    const updated = [...heirs];
    updated[index][field] = value;
    setHeirs(updated);
  };

  const calculate = async () => {
    if (!totalEstate || heirs.length === 0) {
      alert('Sila masukkan jumlah harta dan sekurang-kurangnya satu waris');
      return;
    }

    try {
      setLoading(true);
      const response = await axios.post(`${API}/inheritance/calculate`, {
        total_estate: parseFloat(totalEstate),
        heirs: heirs
      });
      setResults(response.data);
    } catch (error) {
      console.error('Error calculating:', error);
      alert('Ralat semasa mengira. Sila cuba lagi.');
    } finally {
      setLoading(false);
    }
  };

  const resetForm = () => {
    setTotalEstate('');
    setHeirs([]);
    setResults(null);
  };

  return (
    <div className="min-h-screen bg-gray-50 pb-24">
      {/* Header */}
      <div className="bg-gradient-to-br from-amber-500 to-orange-600 text-white py-8 px-6">
        <div className="max-w-4xl mx-auto">
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
          >
            <div className="flex items-center gap-3 mb-4">
              <CalcIcon className="w-8 h-8" />
              <h1 className="font-serif text-3xl font-bold">Kalkulator Waris</h1>
            </div>
            <p className="text-amber-100">
              Pengiraan pembahagian pusaka mengikut hukum faraid
            </p>
          </motion.div>
        </div>
      </div>

      <div className="max-w-4xl mx-auto px-6 py-8">
        {/* Info Banner */}
        <motion.div 
          className="bg-blue-50 rounded-xl p-6 mb-8 border-l-4 border-blue-500"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <div className="flex items-start gap-4">
            <Info className="w-6 h-6 text-blue-600 flex-shrink-0 mt-1" />
            <div>
              <h3 className="font-semibold text-gray-900 mb-2">Nota Penting</h3>
              <p className="text-sm text-gray-700 leading-relaxed">
                Kalkulator ini menggunakan pengiraan asas faraid mengikut mazhab Syafi'i. 
                Untuk kes kompleks atau situasi khusus, sila rujuk pakar faraid atau mufti.
              </p>
            </div>
          </div>
        </motion.div>

        {!results ? (
          // Input Form
          <div className="space-y-6">
            {/* Total Estate */}
            <motion.div 
              className="bg-white rounded-2xl p-6 shadow-soft"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.1 }}
            >
              <label className="block text-sm font-semibold text-gray-700 mb-3">
                Jumlah Harta Pusaka (RM)
              </label>
              <input
                type="number"
                value={totalEstate}
                onChange={(e) => setTotalEstate(e.target.value)}
                placeholder="Contoh: 500000"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-amber-500 focus:border-transparent"
                data-testid="total-estate-input"
              />
            </motion.div>

            {/* Heirs List */}
            <motion.div 
              className="bg-white rounded-2xl p-6 shadow-soft"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2 }}
            >
              <div className="flex items-center justify-between mb-4">
                <label className="text-sm font-semibold text-gray-700">
                  Senarai Waris
                </label>
                <button
                  onClick={addHeir}
                  className="flex items-center gap-2 px-4 py-2 bg-amber-500 text-white rounded-full hover:bg-amber-600 transition-colors"
                  data-testid="add-heir-btn"
                >
                  <Plus className="w-4 h-4" />
                  Tambah Waris
                </button>
              </div>

              {heirs.length === 0 ? (
                <div className="text-center py-8 text-gray-500">
                  Belum ada waris ditambah. Klik "Tambah Waris" untuk bermula.
                </div>
              ) : (
                <div className="space-y-4">
                  {heirs.map((heir, index) => (
                    <div key={index} className="border border-gray-200 rounded-lg p-4" data-testid={`heir-${index}`}>
                      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                        <div>
                          <label className="block text-xs text-gray-600 mb-1">Nama</label>
                          <input
                            type="text"
                            value={heir.name}
                            onChange={(e) => updateHeir(index, 'name', e.target.value)}
                            placeholder="Nama waris"
                            className="w-full px-3 py-2 border border-gray-300 rounded-lg text-sm"
                            data-testid={`heir-name-${index}`}
                          />
                        </div>
                        <div>
                          <label className="block text-xs text-gray-600 mb-1">Hubungan</label>
                          <select
                            value={heir.relationship}
                            onChange={(e) => updateHeir(index, 'relationship', e.target.value)}
                            className="w-full px-3 py-2 border border-gray-300 rounded-lg text-sm"
                            data-testid={`heir-relationship-${index}`}
                          >
                            <option value="">Pilih hubungan</option>
                            {relationshipOptions.map(opt => (
                              <option key={opt.value} value={opt.value}>{opt.label}</option>
                            ))}
                          </select>
                        </div>
                        <div className="flex items-end gap-2">
                          <label className="flex items-center gap-2 text-sm">
                            <input
                              type="checkbox"
                              checked={heir.is_alive}
                              onChange={(e) => updateHeir(index, 'is_alive', e.target.checked)}
                              className="w-4 h-4 text-amber-500"
                            />
                            Masih hidup
                          </label>
                          <button
                            onClick={() => removeHeir(index)}
                            className="p-2 text-red-600 hover:bg-red-50 rounded-lg transition-colors"
                            data-testid={`remove-heir-${index}`}
                          >
                            <Trash2 className="w-4 h-4" />
                          </button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </motion.div>

            {/* Action Buttons */}
            <div className="flex gap-4">
              <button
                onClick={calculate}
                disabled={loading || !totalEstate || heirs.length === 0}
                className="flex-1 bg-amber-500 text-white py-4 rounded-xl font-semibold hover:bg-amber-600 transition-colors disabled:bg-gray-300 disabled:cursor-not-allowed"
                data-testid="calculate-btn"
              >
                {loading ? 'Mengira...' : 'Kira Pembahagian'}
              </button>
              <button
                onClick={resetForm}
                className="px-6 py-4 border-2 border-gray-300 text-gray-700 rounded-xl font-semibold hover:bg-gray-50 transition-colors"
                data-testid="reset-btn"
              >
                Reset
              </button>
            </div>
          </div>
        ) : (
          // Results View
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="space-y-6"
          >
            <div className="bg-white rounded-2xl p-6 shadow-soft">
              <h2 className="font-serif text-2xl font-bold text-gray-900 mb-6">
                Keputusan Pengiraan
              </h2>

              <div className="bg-amber-50 rounded-xl p-6 mb-6">
                <div className="text-center">
                  <p className="text-sm text-gray-600 mb-2">Jumlah Harta Pusaka</p>
                  <p className="text-3xl font-bold text-amber-600">
                    RM {results.total_estate.toLocaleString()}
                  </p>
                </div>
              </div>

              <h3 className="font-semibold text-gray-900 mb-4">Pembahagian Kepada Waris:</h3>
              <div className="space-y-3">
                {Object.entries(results.shares).map(([name, amount], index) => (
                  <div key={index} className="flex justify-between items-center p-4 bg-gray-50 rounded-lg" data-testid={`result-${index}`}>
                    <span className="font-medium text-gray-900">{name}</span>
                    <span className="text-lg font-bold text-primary">
                      RM {amount.toLocaleString('en-MY', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                    </span>
                  </div>
                ))}
              </div>

              {results.remaining > 0 && (
                <div className="mt-4 p-4 bg-yellow-50 border-l-4 border-yellow-400 rounded">
                  <p className="text-sm text-yellow-800">
                    <strong>Baki:</strong> RM {results.remaining.toLocaleString('en-MY', { minimumFractionDigits: 2 })}
                    <br />
                    <span className="text-xs">Baki ini boleh diagihkan kepada waris 'asabah atau ke Baitul Mal</span>
                  </p>
                </div>
              )}

              {results.note && (
                <div className="mt-4 p-4 bg-blue-50 rounded-lg">
                  <p className="text-sm text-blue-800">
                    <strong>Nota:</strong> {results.note}
                  </p>
                </div>
              )}
            </div>

            <button
              onClick={resetForm}
              className="w-full py-4 border-2 border-amber-500 text-amber-600 rounded-xl font-semibold hover:bg-amber-50 transition-colors"
              data-testid="new-calculation-btn"
            >
              Pengiraan Baru
            </button>
          </motion.div>
        )}

        {/* Mazhab Comparison Info */}
        <motion.div 
          className="mt-8 bg-white rounded-2xl p-6 shadow-soft"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
        >
          <h3 className="font-serif text-xl font-semibold text-gray-900 mb-4">
            Perbezaan Pendapat Mazhab dalam Faraid
          </h3>
          <div className="space-y-4 text-sm text-gray-700">
            <div className="border-l-4 border-green-500 pl-4">
              <h4 className="font-semibold text-gray-900 mb-1">Mazhab Syafi'i</h4>
              <p>Menggunakan sistem 'aul dan radd dalam pengiraan. Bahagian isteri 1/8 jika ada anak.</p>
            </div>
            <div className="border-l-4 border-blue-500 pl-4">
              <h4 className="font-semibold text-gray-900 mb-1">Mazhab Hanafi</h4>
              <p>Mengutamakan asabah. Cucu perempuan dari anak lelaki mendapat bahagian jika tidak ada anak perempuan.</p>
            </div>
            <div className="border-l-4 border-purple-500 pl-4">
              <h4 className="font-semibold text-gray-900 mb-1">Mazhab Maliki</h4>
              <p>Pendapat yang hampir sama dengan Syafi'i tetapi ada perbezaan dalam kes tertentu seperti 'musyarakah'.</p>
            </div>
            <div className="border-l-4 border-orange-500 pl-4">
              <h4 className="font-semibold text-gray-900 mb-1">Mazhab Hanbali</h4>
              <p>Mengikuti pendapat majoriti ulama dalam kebanyakan kes faraid. Ada perbezaan kecil dalam kes 'gharrawain'.</p>
            </div>
          </div>
        </motion.div>
      </div>

      <BottomNav />
    </div>
  );
};

export default Calculator;