import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { MapPin, Navigation, Phone } from 'lucide-react';
import axios from 'axios';
import BottomNav from '@/components/BottomNav';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const LocationFinder = () => {
  const [locations, setLocations] = useState([]);
  const [selectedType, setSelectedType] = useState('masjid');
  const [loading, setLoading] = useState(false);
  const [userLocation, setUserLocation] = useState(null);

  useEffect(() => {
    fetchLocations();
    getUserLocation();
  }, [selectedType]);

  const getUserLocation = () => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (position) => {
          setUserLocation({
            lat: position.coords.latitude,
            lng: position.coords.longitude
          });
        },
        (error) => {
          console.log('Geolocation error:', error);
        }
      );
    }
  };

  const fetchLocations = async () => {
    try {
      setLoading(true);
      const response = await axios.get(`${API}/locations?type=${selectedType}`);
      setLocations(response.data);
    } catch (error) {
      console.error('Error fetching locations:', error);
    } finally {
      setLoading(false);
    }
  };

  const openInMaps = (location) => {
    const url = `https://www.google.com/maps/search/?api=1&query=${location.latitude},${location.longitude}`;
    window.open(url, '_blank');
  };

  const calculateDistance = (lat1, lon1, lat2, lon2) => {
    const R = 6371; // Radius of the earth in km
    const dLat = deg2rad(lat2 - lat1);
    const dLon = deg2rad(lon2 - lon1);
    const a = 
      Math.sin(dLat/2) * Math.sin(dLat/2) +
      Math.cos(deg2rad(lat1)) * Math.cos(deg2rad(lat2)) * 
      Math.sin(dLon/2) * Math.sin(dLon/2);
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
    const d = R * c; // Distance in km
    return d.toFixed(1);
  };

  const deg2rad = (deg) => {
    return deg * (Math.PI/180);
  };

  return (
    <div className="min-h-screen bg-gray-50 pb-24">
      {/* Header */}
      <div className="bg-gradient-to-br from-rose-500 to-pink-600 text-white py-8 px-6">
        <div className="max-w-4xl mx-auto">
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
          >
            <div className="flex items-center gap-3 mb-4">
              <MapPin className="w-8 h-8" />
              <h1 className="font-serif text-3xl font-bold">Pencari Lokasi</h1>
            </div>
            <p className="text-rose-100">
              Cari masjid dan tanah perkuburan berdekatan
            </p>
          </motion.div>
        </div>
      </div>

      {/* Type Selector */}
      <div className="bg-white border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-4xl mx-auto px-6 py-4">
          <div className="flex gap-4">
            <button
              onClick={() => setSelectedType('masjid')}
              className={`flex-1 py-3 rounded-xl font-semibold transition-all ${
                selectedType === 'masjid'
                  ? 'bg-primary text-white shadow-md'
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
              data-testid="type-masjid"
            >
              🕌 Masjid
            </button>
            <button
              onClick={() => setSelectedType('cemetery')}
              className={`flex-1 py-3 rounded-xl font-semibold transition-all ${
                selectedType === 'cemetery'
                  ? 'bg-primary text-white shadow-md'
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
              data-testid="type-cemetery"
            >
              🪦 Tanah Perkuburan
            </button>
          </div>
        </div>
      </div>

      {/* Location List */}
      <div className="max-w-4xl mx-auto px-6 py-8">
        {loading ? (
          <div className="flex items-center justify-center py-12">
            <div className="animate-pulse text-primary">Loading...</div>
          </div>
        ) : locations.length === 0 ? (
          <div className="text-center py-12 text-gray-500">
            Tiada lokasi dijumpai.
          </div>
        ) : (
          <div className="space-y-4">
            {locations.map((location, index) => (
              <motion.div
                key={location.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.05 }}
                className="bg-white rounded-2xl p-6 shadow-soft hover:shadow-hover transition-all"
                data-testid={`location-${index}`}
              >
                <div className="flex items-start justify-between mb-4">
                  <div className="flex-1">
                    <h3 className="font-serif text-xl font-semibold text-gray-900 mb-2">
                      {location.name}
                    </h3>
                    <p className="text-sm text-gray-600 flex items-start gap-2">
                      <MapPin className="w-4 h-4 flex-shrink-0 mt-0.5" />
                      {location.address}
                    </p>
                    {location.phone && (
                      <p className="text-sm text-gray-600 flex items-center gap-2 mt-2">
                        <Phone className="w-4 h-4" />
                        <a href={`tel:${location.phone}`} className="text-primary hover:underline">
                          {location.phone}
                        </a>
                      </p>
                    )}
                  </div>
                  {userLocation && (
                    <div className="text-right ml-4">
                      <div className="text-xs text-gray-500 mb-1">Jarak</div>
                      <div className="text-lg font-bold text-primary">
                        {calculateDistance(
                          userLocation.lat,
                          userLocation.lng,
                          location.latitude,
                          location.longitude
                        )} km
                      </div>
                    </div>
                  )}
                </div>

                <button
                  onClick={() => openInMaps(location)}
                  className="w-full bg-primary text-white py-3 rounded-xl font-semibold hover:bg-primary/90 transition-colors flex items-center justify-center gap-2"
                  data-testid={`open-maps-${index}`}
                >
                  <Navigation className="w-4 h-4" />
                  Buka dalam Google Maps
                </button>
              </motion.div>
            ))}
          </div>
        )}

        {/* Info Box */}
        <motion.div 
          className="mt-8 bg-blue-50 rounded-xl p-6"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
        >
          <h3 className="font-semibold text-gray-900 mb-3">
            💡 Tips Berguna
          </h3>
          <ul className="text-sm text-gray-700 space-y-2">
            <li>• Sentiasa hubungi masjid terlebih dahulu untuk pengesahan</li>
            <li>• Pastikan dokumen kematian lengkap sebelum ke tanah perkuburan</li>
            <li>• Elakkan waktu puncak (Jumaat, cuti umum) jika boleh</li>
          </ul>
        </motion.div>
      </div>

      <BottomNav />
    </div>
  );
};

export default LocationFinder;