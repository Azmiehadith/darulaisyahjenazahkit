import { motion } from 'framer-motion';
import { Phone, MapPin, Mail, Users, Heart } from 'lucide-react';
import BottomNav from '@/components/BottomNav';
import { useNavigate } from 'react-router-dom';

const About = () => {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-gray-50 pb-24">
      {/* Header */}
      <div className="bg-primary text-white py-8 px-6">
        <div className="max-w-4xl mx-auto">
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            className="flex items-center gap-4"
          >
            <img 
              src="https://customer-assets.emergentagent.com/job_janazahkit/artifacts/t96odd0e_image.png" 
              alt="Darul Aisyah Logo" 
              className="h-16 w-auto"
            />
            <div>
              <h1 className="font-serif text-3xl font-bold mb-2">Tentang Kami</h1>
              <p className="text-emerald-100">
                Khairat Kematian Dan Pengurusan Jenazah Darul Aisyah
              </p>
            </div>
          </motion.div>
        </div>
      </div>

      <div className="max-w-4xl mx-auto px-6 py-8 space-y-6">
        {/* Mission */}
        <motion.div 
          className="bg-white rounded-2xl p-8 shadow-soft"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <div className="flex items-start gap-4 mb-4">
            <div className="w-12 h-12 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0">
              <Heart className="w-6 h-6 text-primary" />
            </div>
            <div>
              <h2 className="font-serif text-2xl font-bold text-gray-900 mb-3">
                Misi Kami
              </h2>
              <p className="text-gray-700 leading-relaxed mb-4">
                Membantu umat Islam memahami dan melaksanakan pengurusan jenazah mengikut ajaran Al-Quran dan Sunnah dengan panduan yang mudah, sahih, dan komprehensif.
              </p>
              <p className="text-gray-700 leading-relaxed">
                Aplikasi JenazahkuSunnah dibangunkan untuk memberi kemudahan kepada masyarakat Muslim dalam menghadapi situasi kematian dengan panduan lengkap berdasarkan 4 mazhab utama Islam.
              </p>
            </div>
          </div>
        </motion.div>

        {/* Developer Info */}
        <motion.div 
          className="bg-gradient-to-br from-emerald-500 to-teal-600 rounded-2xl p-8 shadow-lg text-white"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
        >
          <div className="flex items-start gap-4 mb-6">
            <div className="w-12 h-12 bg-white/20 rounded-full flex items-center justify-center flex-shrink-0">
              <Users className="w-6 h-6 text-white" />
            </div>
            <div>
              <h2 className="font-serif text-2xl font-bold mb-2">
                Dibangunkan Oleh
              </h2>
              <p className="text-emerald-100 text-sm">
                Khairat Kematian Dan Pengurusan Jenazah Darul Aisyah
              </p>
            </div>
          </div>

          <div className="bg-white/10 backdrop-blur-sm rounded-xl p-6">
            <h3 className="font-semibold text-lg mb-4">Encik Azmi Hadith</h3>
            <p className="text-emerald-100 mb-4">
              Pengerusi Khairat Kematian Dan Pengurusan Jenazah Darul Aisyah
            </p>
            <p className="text-sm text-emerald-100 leading-relaxed">
              Berpengalaman dalam pengurusan jenazah dan khairat kematian, berdedikasi untuk membantu masyarakat Islam dengan panduan yang sahih dan mudah difahami.
            </p>
          </div>
        </motion.div>

        {/* Contact Information */}
        <motion.div 
          className="bg-white rounded-2xl p-8 shadow-soft"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
        >
          <h2 className="font-serif text-2xl font-bold text-gray-900 mb-6">
            Hubungi Kami
          </h2>

          <div className="space-y-6">
            {/* Address */}
            <div className="flex items-start gap-4">
              <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center flex-shrink-0">
                <MapPin className="w-5 h-5 text-blue-600" />
              </div>
              <div>
                <h3 className="font-semibold text-gray-900 mb-1">Alamat</h3>
                <p className="text-gray-700">
                  No 07 Kampung Tanjung Aru Lama<br />
                  88100 Kota Kinabalu, Sabah<br />
                  Malaysia
                </p>
              </div>
            </div>

            {/* Phone */}
            <div className="flex items-start gap-4">
              <div className="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center flex-shrink-0">
                <Phone className="w-5 h-5 text-green-600" />
              </div>
              <div>
                <h3 className="font-semibold text-gray-900 mb-2">Telefon</h3>
                <div className="space-y-1">
                  <a 
                    href="tel:0109351415" 
                    className="block text-primary hover:text-primary/80 font-medium"
                  >
                    010-935 1415
                  </a>
                  <a 
                    href="tel:0149111415" 
                    className="block text-primary hover:text-primary/80 font-medium"
                  >
                    014-911 1415
                  </a>
                </div>
              </div>
            </div>

            {/* WhatsApp Quick Actions */}
            <div className="pt-4 border-t border-gray-200">
              <h3 className="font-semibold text-gray-900 mb-3">Hubungi Melalui WhatsApp</h3>
              <div className="flex flex-wrap gap-3">
                <a
                  href="https://wa.me/60109351415"
                  target="_blank"
                  rel="noopener noreferrer"
                  className="px-6 py-3 bg-green-500 text-white rounded-full hover:bg-green-600 transition-colors font-medium text-sm flex items-center gap-2"
                >
                  <Phone className="w-4 h-4" />
                  WhatsApp: 010-935 1415
                </a>
                <a
                  href="https://wa.me/60149111415"
                  target="_blank"
                  rel="noopener noreferrer"
                  className="px-6 py-3 bg-green-500 text-white rounded-full hover:bg-green-600 transition-colors font-medium text-sm flex items-center gap-2"
                >
                  <Phone className="w-4 h-4" />
                  WhatsApp: 014-911 1415
                </a>
              </div>
            </div>
          </div>
        </motion.div>

        {/* Services */}
        <motion.div 
          className="bg-white rounded-2xl p-8 shadow-soft"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
        >
          <h2 className="font-serif text-2xl font-bold text-gray-900 mb-6">
            Perkhidmatan Kami
          </h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="p-4 bg-emerald-50 rounded-lg">
              <h3 className="font-semibold text-gray-900 mb-2">🕌 Pengurusan Jenazah</h3>
              <p className="text-sm text-gray-700">
                Perkhidmatan lengkap dari memandikan hingga pengebumian mengikut sunnah
              </p>
            </div>

            <div className="p-4 bg-blue-50 rounded-lg">
              <h3 className="font-semibold text-gray-900 mb-2">📚 Khidmat Nasihat</h3>
              <p className="text-sm text-gray-700">
                Konsultasi tentang pengurusan jenazah dan hukum hakam berkaitan
              </p>
            </div>

            <div className="p-4 bg-amber-50 rounded-lg">
              <h3 className="font-semibold text-gray-900 mb-2">💰 Khairat Kematian</h3>
              <p className="text-sm text-gray-700">
                Bantuan kewangan dan pengurusan untuk ahli keluarga si mati
              </p>
            </div>

            <div className="p-4 bg-purple-50 rounded-lg">
              <h3 className="font-semibold text-gray-900 mb-2">🤝 Pendidikan Komuniti</h3>
              <p className="text-sm text-gray-700">
                Kursus dan ceramah tentang pengurusan jenazah mengikut Islam
              </p>
            </div>
          </div>
        </motion.div>

        {/* Call to Action */}
        <motion.div 
          className="bg-gradient-to-br from-primary to-emerald-700 rounded-2xl p-8 text-center shadow-lg"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
        >
          <h2 className="font-serif text-2xl font-bold text-white mb-4">
            Perlukan Bantuan?
          </h2>
          <p className="text-emerald-100 mb-6">
            Jangan ragu untuk menghubungi kami. Kami sedia membantu anda 24/7.
          </p>
          <div className="flex flex-wrap gap-4 justify-center">
            <a
              href="tel:0109351415"
              className="px-8 py-4 bg-white text-primary rounded-full font-semibold hover:bg-emerald-50 transition-colors"
            >
              Hubungi Sekarang
            </a>
            <button
              onClick={() => navigate('/dashboard')}
              className="px-8 py-4 bg-emerald-600 text-white rounded-full font-semibold hover:bg-emerald-700 transition-colors"
            >
              Kembali ke Dashboard
            </button>
          </div>
        </motion.div>
      </div>

      <BottomNav />
    </div>
  );
};

export default About;
