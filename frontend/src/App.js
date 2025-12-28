import { BrowserRouter, Routes, Route } from 'react-router-dom';
import '@/App.css';
import LandingPage from '@/pages/LandingPage';
import Dashboard from '@/pages/Dashboard';
import GuidePage from '@/pages/GuidePage';
import Calculator from '@/pages/Calculator';
import LocationFinder from '@/pages/LocationFinder';
import Chatbot from '@/pages/Chatbot';
import QiblaCompass from '@/pages/QiblaCompass';
import Prayers from '@/pages/Prayers';
import About from '@/pages/About';

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<LandingPage />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/panduan" element={<GuidePage />} />
          <Route path="/kalkulator" element={<Calculator />} />
          <Route path="/lokasi" element={<LocationFinder />} />
          <Route path="/chat" element={<Chatbot />} />
          <Route path="/kiblat" element={<QiblaCompass />} />
          <Route path="/doa" element={<Prayers />} />
          <Route path="/tentang" element={<About />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;