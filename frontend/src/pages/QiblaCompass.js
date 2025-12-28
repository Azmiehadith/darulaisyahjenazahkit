import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Compass, Navigation } from 'lucide-react';
import BottomNav from '@/components/BottomNav';

const QiblaCompass = () => {
  const [heading, setHeading] = useState(0);
  const [qiblaDirection, setQiblaDirection] = useState(null);
  const [location, setLocation] = useState(null);
  const [error, setError] = useState('');
  const [permissionGranted, setPermissionGranted] = useState(false);

  useEffect(() => {
    getLocation();
  }, []);

  useEffect(() => {
    if (permissionGranted && 'DeviceOrientationEvent' in window) {
      window.addEventListener('deviceorientation', handleOrientation);
      return () => window.removeEventListener('deviceorientation', handleOrientation);
    }
  }, [permissionGranted]);

  const requestPermission = async () => {
    if (typeof DeviceOrientationEvent !== 'undefined' && typeof DeviceOrientationEvent.requestPermission === 'function') {
      try {
        const permission = await DeviceOrientationEvent.requestPermission();
        if (permission === 'granted') {
          setPermissionGranted(true);
        }
      } catch (error) {
        console.error('Permission denied:', error);
        setError('Permission untuk kompas ditolak');
      }
    } else {
      setPermissionGranted(true);
    }
  };

  const handleOrientation = (event) => {
    const alpha = event.alpha; // rotation around z-axis
    if (alpha !== null) {
      setHeading(360 - alpha);
    }
  };

  const getLocation = () => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (position) => {
          const { latitude, longitude } = position.coords;
          setLocation({ lat: latitude, lng: longitude });
          calculateQibla(latitude, longitude);
        },
        (error) => {
          setError('Tidak dapat mendapatkan lokasi. Sila benarkan akses lokasi.');
        }
      );
    } else {
      setError('Geolocation tidak disokong oleh pelayar anda.');
    }
  };

  const calculateQibla = (lat, lng) => {
    // Kaaba coordinates
    const kaabaLat = 21.4225;
    const kaabaLng = 39.8262;

    const dLon = (kaabaLng - lng) * Math.PI / 180;
    const lat1 = lat * Math.PI / 180;
    const lat2 = kaabaLat * Math.PI / 180;

    const y = Math.sin(dLon) * Math.cos(lat2);
    const x = Math.cos(lat1) * Math.sin(lat2) - Math.sin(lat1) * Math.cos(lat2) * Math.cos(dLon);
    
    let bearing = Math.atan2(y, x) * 180 / Math.PI;
    bearing = (bearing + 360) % 360;

    setQiblaDirection(bearing);
  };

  const qiblaAngle = qiblaDirection !== null ? qiblaDirection - heading : 0;

  return (
    <div className="min-h-screen bg-gray-50 pb-24">
      {/* Header */}
      <div className="bg-gradient-to-br from-purple-500 to-violet-600 text-white py-8 px-6">
        <div className="max-w-4xl mx-auto">
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
          >
            <div className="flex items-center gap-3 mb-4">
              <Compass className="w-8 h-8" />
              <h1 className="font-serif text-3xl font-bold">Panduan Kiblat</h1>
            </div>
            <p className="text-purple-100">
              Cari arah kiblat untuk solat jenazah
            </p>
          </motion.div>
        </div>
      </div>

      <div className="max-w-4xl mx-auto px-6 py-8">
        {error ? (
          <div className="bg-red-50 border border-red-200 rounded-xl p-6 text-center">
            <p className="text-red-800">{error}</p>
            <button
              onClick={getLocation}
              className="mt-4 px-6 py-2 bg-red-500 text-white rounded-full hover:bg-red-600 transition-colors"
            >
              Cuba Lagi
            </button>
          </div>
        ) : !location ? (
          <div className="text-center py-12">
            <div className="animate-pulse text-primary mb-4">Mendapatkan lokasi...</div>
          </div>
        ) : (
          <div className="space-y-8">
            {/* Compass */}
            <motion.div 
              className="bg-white rounded-3xl p-8 shadow-xl"
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
            >
              <div className="relative w-full aspect-square max-w-sm mx-auto">
                {/* Compass Background */}
                <div className="absolute inset-0 rounded-full bg-gradient-to-br from-gray-100 to-gray-200 shadow-inner"></div>
                
                {/* Cardinal Directions */}
                <div className="absolute inset-0 flex items-center justify-center">
                  <div className="relative w-full h-full">
                    <div className="absolute top-4 left-1/2 -translate-x-1/2 text-lg font-bold text-gray-700">U</div>
                    <div className="absolute bottom-4 left-1/2 -translate-x-1/2 text-lg font-bold text-gray-700">S</div>
                    <div className="absolute left-4 top-1/2 -translate-y-1/2 text-lg font-bold text-gray-700">B</div>
                    <div className="absolute right-4 top-1/2 -translate-y-1/2 text-lg font-bold text-gray-700">T</div>
                  </div>
                </div>

                {/* Qibla Needle */}
                <motion.div
                  className="absolute inset-0 flex items-center justify-center"
                  animate={{ rotate: qiblaAngle }}
                  transition={{ type: 'spring', stiffness: 50, damping: 20 }}
                >
                  <div className="relative w-2 h-32">
                    <div className="absolute top-0 left-0 w-full h-1/2 bg-gradient-to-t from-green-500 to-green-600 rounded-t-full shadow-lg"></div>
                    <div className="absolute bottom-0 left-0 w-full h-1/2 bg-gradient-to-b from-red-500 to-red-600 rounded-b-full shadow-lg"></div>
                  </div>
                </motion.div>

                {/* Center Dot */}
                <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-4 h-4 bg-gray-800 rounded-full shadow-lg"></div>
              </div>

              <div className="mt-8 text-center">
                <p className="text-sm text-gray-600 mb-2">Arah Kiblat</p>
                <p className="text-4xl font-bold text-primary mb-1">
                  {qiblaDirection !== null ? Math.round(qiblaDirection) : '--'}°
                </p>
                <p className="text-xs text-gray-500">
                  Hijau menunjuk ke arah Kaabah
                </p>
              </div>
            </motion.div>

            {/* Instructions */}
            {!permissionGranted && (
              <motion.div 
                className="bg-yellow-50 rounded-xl p-6 text-center"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
              >
                <p className="text-gray-700 mb-4">
                  Untuk menggunakan kompas, sila benarkan akses kepada sensor peranti.
                </p>
                <button
                  onClick={requestPermission}
                  className="px-6 py-3 bg-primary text-white rounded-full hover:bg-primary/90 transition-colors"
                  data-testid="enable-compass-btn"
                >
                  Aktifkan Kompas
                </button>
              </motion.div>
            )}

            {/* Info */}
            <motion.div 
              className="bg-blue-50 rounded-xl p-6"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2 }}
            >
              <h3 className="font-semibold text-gray-900 mb-3 flex items-center gap-2">
                <Navigation className="w-5 h-5 text-blue-600" />
                Cara Penggunaan
              </h3>
              <ol className="text-sm text-gray-700 space-y-2 list-decimal list-inside">
                <li>Pastikan telefon anda dalam keadaan mendatar</li>
                <li>Jauhkan dari objek magnetik (speaker, motor)</li>
                <li>Pusingkan telefon sehingga anak panah hijau menunjuk ke hadapan</li>
                <li>Arah hadapan anda adalah arah kiblat</li>
              </ol>
            </motion.div>

            {/* Location Info */}
            {location && (
              <motion.div 
                className="bg-white rounded-xl p-6 shadow-sm"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.3 }}
              >
                <h3 className="font-semibold text-gray-900 mb-3">Lokasi Semasa</h3>
                <p className="text-sm text-gray-600">
                  Lat: {location.lat.toFixed(6)}, Lng: {location.lng.toFixed(6)}
                </p>
              </motion.div>
            )}

            {/* Mazhab Info */}
            <motion.div 
              className="bg-white rounded-xl p-6 shadow-sm"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.4 }}
            >
              <h3 className="font-serif text-lg font-semibold text-gray-900 mb-4">
                Hukum Menghadap Kiblat
              </h3>
              <div className="space-y-3 text-sm text-gray-700">
                <div className="border-l-4 border-green-500 pl-4">
                  <h4 className="font-semibold mb-1">Kesemua Mazhab</h4>
                  <p>Wajib menghadap kiblat ketika solat jenazah. Jenazah diletakkan dengan kepala di sebelah kanan imam, kaki di sebelah kiri, menghadap kiblat.</p>
                </div>
              </div>
            </motion.div>
          </div>
        )}
      </div>

      <BottomNav />
    </div>
  );
};

export default QiblaCompass;