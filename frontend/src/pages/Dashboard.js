import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { BookOpen, Calculator, MapPin, MessageCircle, Compass, Scroll, Home } from 'lucide-react';
import BottomNav from '@/components/BottomNav';

const Dashboard = () => {
  const navigate = useNavigate();

  const mainFeatures = [
    {
      icon: <BookOpen className="w-10 h-10" />,
      title: "Panduan Jenazah",
      description: "Langkah demi langkah dari kematian hingga pengebumian",
      path: "/panduan",
      color: "from-emerald-500 to-teal-600"
    },
    {
      icon: <Calculator className="w-10 h-10" />,
      title: "Kalkulator Waris",
      description: "Pengiraan pembahagian pusaka mengikut faraid",
      path: "/kalkulator",
      color: "from-amber-500 to-orange-600"
    },
    {
      icon: <MessageCircle className="w-10 h-10" />,
      title: "AI Chatbot",
      description: "Tanya apa-apa soalan tentang jenazah",
      path: "/chat",
      color: "from-blue-500 to-indigo-600"
    },
    {
      icon: <MapPin className="w-10 h-10" />,
      title: "Pencari Lokasi",
      description: "Masjid & tanah perkuburan berdekatan",
      path: "/lokasi",
      color: "from-rose-500 to-pink-600"
    },
    {
      icon: <Compass className="w-10 h-10" />,
      title: "Panduan Kiblat",
      description: "Arah kiblat untuk solat jenazah",
      path: "/kiblat",
      color: "from-purple-500 to-violet-600"
    },
    {
      icon: <Scroll className="w-10 h-10" />,
      title: "Koleksi Doa",
      description: "Doa-doa berkaitan kematian dan jenazah",
      path: "/doa",
      color: "from-cyan-500 to-teal-600"
    }
  ];

  return (
    <div className="min-h-screen bg-gray-50 pb-24" data-testid="dashboard">
      {/* Header */}
      <div className="bg-primary text-white py-8 px-6">
        <div className="max-w-7xl mx-auto">
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            className="flex items-center justify-between"
          >
            <div className="flex items-center gap-4">
              <img 
                src="https://customer-assets.emergentagent.com/job_janazahkit/artifacts/t96odd0e_image.png" 
                alt="Darul Aisyah Logo" 
                className="h-16 w-auto"
              />
              <div>
                <h1 className="font-serif text-3xl md:text-4xl font-bold mb-2">
                  Dashboard
                </h1>
                <p className="text-emerald-100">
                  Assalamualaikum, selamat datang kembali
                </p>
              </div>
            </div>
          </motion.div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-6 py-8">
        {/* Quick Info */}
        <motion.div 
          className="bg-white rounded-2xl p-6 mb-8 shadow-soft border border-emerald-100/50"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
        >
          <div className="flex items-start gap-4">
            <div className="w-12 h-12 bg-amber-50 rounded-full flex items-center justify-center text-amber-600 flex-shrink-0">
              <span className="text-2xl">ℹ️</span>
            </div>
            <div>
              <h3 className="font-semibold text-gray-900 mb-2">Maklumat Penting</h3>
              <p className="text-sm text-gray-600 leading-relaxed">
                Dalam situasi kematian, penting untuk bertindak dengan tenang dan mengikut sunnah. 
                Gunakan panduan kami untuk membantu anda melalui proses ini dengan penuh ketenangan.
              </p>
            </div>
          </div>
        </motion.div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {mainFeatures.map((feature, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.1 * (index + 1) }}
              onClick={() => navigate(feature.path)}
              className="bg-white rounded-2xl overflow-hidden shadow-soft hover:shadow-hover transition-all duration-300 cursor-pointer card-hover border border-gray-100"
              whileHover={{ y: -4 }}
              data-testid={`dashboard-feature-${index}`}
            >
              <div className={`h-32 bg-gradient-to-br ${feature.color} flex items-center justify-center text-white`}>
                {feature.icon}
              </div>
              <div className="p-6">
                <h3 className="font-serif text-xl font-semibold text-gray-900 mb-2">
                  {feature.title}
                </h3>
                <p className="text-gray-600 text-sm leading-relaxed">
                  {feature.description}
                </p>
              </div>
            </motion.div>
          ))}
        </div>

        {/* Emergency Contact */}
        <motion.div 
          className="mt-8 bg-red-50 rounded-2xl p-6 border-2 border-red-200"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.8 }}
        >
          <div className="flex items-start gap-4">
            <div className="w-12 h-12 bg-red-100 rounded-full flex items-center justify-center text-red-600 flex-shrink-0">
              <span className="text-2xl">🚨</span>
            </div>
            <div>
              <h3 className="font-semibold text-red-900 mb-2">Talian Kecemasan</h3>
              <p className="text-sm text-red-800 mb-3">
                Dalam kecemasan, hubungi:
              </p>
              <ul className="text-sm text-red-800 space-y-1">
                <li>• Ambulans: <strong>999</strong></li>
                <li>• Pusat Kesihatan: <strong>1300-88-9911</strong></li>
                <li>• Imam/Ustaz tempatan untuk bimbingan</li>
              </ul>
            </div>
          </div>
        </motion.div>

        {/* Contact Info */}
        <motion.div 
          className="mt-6 bg-emerald-50 rounded-2xl p-6 border border-emerald-200"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.9 }}
        >
          <div className="flex items-start justify-between">
            <div>
              <h3 className="font-semibold text-gray-900 mb-2">Perlukan Bantuan Pengurusan Jenazah?</h3>
              <p className="text-sm text-gray-700 mb-3">
                Khairat Kematian Dan Pengurusan Jenazah Darul Aisyah
              </p>
              <div className="flex flex-wrap gap-3">
                <a 
                  href="tel:0109351415" 
                  className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors text-sm font-medium"
                >
                  📞 010-935 1415
                </a>
                <a 
                  href="tel:0149111415" 
                  className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors text-sm font-medium"
                >
                  📞 014-911 1415
                </a>
              </div>
            </div>
          </div>
          <div className="mt-4 pt-4 border-t border-emerald-200">
            <button
              onClick={() => navigate('/tentang')}
              className="text-sm text-primary hover:text-primary/80 font-medium"
            >
              Maklumat Lanjut →
            </button>
          </div>
        </motion.div>
      </div>

      <BottomNav />
    </div>
  );
};

export default Dashboard;