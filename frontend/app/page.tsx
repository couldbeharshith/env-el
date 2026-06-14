'use client';

import { useState } from 'react';

interface RankingResponse {
  ranking: string[];
  scores: { Solar: number; Wind: number };
  top: string;
  features: {
    solar_irradiance: number;
    wind_speed: number;
    temperature: number;
    cloud_proxy: number;
  };
  explanation: string;
  secondary_explanation: string;
  data_source: string;
}

export default function Home() {
  const [latitude, setLatitude] = useState<string>('12.95');
  const [longitude, setLongitude] = useState<string>('77.50');
  const [result, setResult] = useState<RankingResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setLoading(true);

    try {
      const response = await fetch('http://localhost:8000/rank', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          latitude: parseFloat(latitude),
          longitude: parseFloat(longitude),
        }),
      });

      if (!response.ok) throw new Error('Failed to rank location');
      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-black">
      {/* Header */}
      <header className="border-b border-gray-900">
        <div className="max-w-7xl mx-auto px-8 py-8">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-4xl font-bold text-white tracking-tight">RenewOpt</h1>
              <p className="text-gray-500 text-sm mt-2 font-medium">Renewable Energy Intelligence Platform</p>
            </div>
            <div className="hidden md:flex items-center gap-6 text-sm text-gray-400">
              <span className="px-3 py-1.5 bg-gray-900 rounded-full">AI-Powered</span>
              <span className="px-3 py-1.5 bg-gray-900 rounded-full">Real-time Analysis</span>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-8 py-12">
        {/* Quick Location Buttons */}
        <section className="mb-8">
          <div className="flex items-center justify-center gap-4 flex-wrap">
            <span className="text-sm font-semibold text-gray-400 uppercase tracking-wider">Quick Locations:</span>
            <button
              onClick={() => {
                setLatitude('12.92');
                setLongitude('77.50');
              }}
              className="px-6 py-3 bg-gray-800 hover:bg-gray-700 border border-gray-700 hover:border-blue-600 rounded-xl text-base text-gray-300 font-medium transition-all"
            >
              RVCE,  Bengaluru
            </button>
            <button
              onClick={() => {
                setLatitude('27.65');
                setLongitude('71.31');
              }}
              className="px-6 py-3 bg-gray-800 hover:bg-gray-700 border border-gray-700 hover:border-orange-600 rounded-xl text-base text-gray-300 font-medium transition-all"
            >
              Thar Desert, Rajasthan
            </button>
            <button
              onClick={() => {
                setLatitude('-71.98');
                setLongitude('38.67');
              }}
              className="px-6 py-3 bg-gray-800 hover:bg-gray-700 border border-gray-700 hover:border-cyan-600 rounded-xl text-base text-gray-300 font-medium transition-all"
            >
              Antarctica, South Pole
            </button>
          </div>
        </section>

        {/* Input Section */}
        <section className="mb-12">
          <div className="bg-gradient-to-br from-gray-900 to-black border border-gray-800 rounded-3xl p-8 shadow-2xl">
            <form onSubmit={handleSubmit}>
              <div className="grid md:grid-cols-3 gap-6">
                <div className="space-y-2">
                  <label htmlFor="latitude" className="block text-xs font-semibold text-gray-400 uppercase tracking-wider">
                    Latitude
                  </label>
                  <input
                    id="latitude"
                    type="number"
                    step="0.01"
                    min="-90"
                    max="90"
                    value={latitude}
                    onChange={(e) => setLatitude(e.target.value)}
                    className="w-full px-5 py-4 bg-black border border-gray-800 rounded-2xl text-white text-lg focus:outline-none focus:border-blue-600 focus:ring-2 focus:ring-blue-600/20 transition-all"
                  />
                </div>
                <div className="space-y-2">
                  <label htmlFor="longitude" className="block text-xs font-semibold text-gray-400 uppercase tracking-wider">
                    Longitude
                  </label>
                  <input
                    id="longitude"
                    type="number"
                    step="0.01"
                    min="-180"
                    max="180"
                    value={longitude}
                    onChange={(e) => setLongitude(e.target.value)}
                    className="w-full px-5 py-4 bg-black border border-gray-800 rounded-2xl text-white text-lg focus:outline-none focus:border-blue-600 focus:ring-2 focus:ring-blue-600/20 transition-all"
                  />
                </div>
                <div className="flex items-end">
                  <button
                    type="submit"
                    disabled={loading}
                    className="w-full px-6 py-4 bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-500 hover:to-blue-600 disabled:from-gray-800 disabled:to-gray-900 text-white font-semibold text-lg rounded-2xl transition-all duration-200 shadow-lg hover:shadow-blue-600/25 disabled:shadow-none disabled:cursor-not-allowed disabled:text-gray-600"
                  >
                    {loading ? 'Analyzing...' : 'Analyze Location'}
                  </button>
                </div>
              </div>
            </form>

            {error && (
              <div className="mt-6 px-5 py-4 bg-red-950/50 border border-red-900 rounded-2xl text-red-400 text-sm font-medium">
                {error}
              </div>
            )}
          </div>
        </section>

        {/* Results */}
        {result && (
          <div className="space-y-8">
            {/* Primary Rankings */}
            <div className="grid md:grid-cols-2 gap-6">
              {/* Winner */}
              <div className={`relative overflow-hidden border-2 rounded-3xl p-10 shadow-2xl transition-all ${
                result.top === 'Solar'
                  ? 'bg-gradient-to-br from-orange-600/10 via-black to-black border-orange-600/50 shadow-orange-600/10'
                  : 'bg-gradient-to-br from-blue-600/10 via-black to-black border-blue-600/50 shadow-blue-600/10'
              }`}>
                <div className="absolute top-0 right-0 w-64 h-64 bg-gradient-to-br from-white/5 to-transparent rounded-full blur-3xl" />
                <div className="relative">
                  <div className="flex items-start justify-between mb-8">
                    <div>
                      <div className="inline-block px-3 py-1 bg-white/10 rounded-full text-xs font-bold text-gray-400 uppercase tracking-wider mb-4">
                        Top Recommendation
                      </div>
                      <h2 className={`text-6xl font-bold tracking-tight ${
                        result.top === 'Solar' ? 'text-orange-500' : 'text-blue-500'
                      }`}>
                        {result.top}
                      </h2>
                    </div>
                    <div className="text-right">
                      <div className={`text-5xl font-bold ${
                        result.top === 'Solar' ? 'text-orange-500' : 'text-blue-500'
                      }`}>
                        {result.scores[result.top as 'Solar' | 'Wind']}
                      </div>
                      <div className="text-sm text-gray-500 font-semibold mt-1">SCORE</div>
                    </div>
                  </div>
                  <p className="text-gray-300 text-base leading-relaxed">{result.explanation}</p>
                </div>
              </div>

              {/* Runner Up */}
              <div className={`border rounded-3xl p-10 transition-all ${
                result.ranking[1] === 'Solar'
                  ? 'bg-gradient-to-br from-orange-600/5 to-black border-orange-900/50'
                  : 'bg-gradient-to-br from-blue-600/5 to-black border-blue-900/50'
              }`}>
                <div className="flex items-start justify-between mb-8">
                  <div>
                    <div className="inline-block px-3 py-1 bg-white/5 rounded-full text-xs font-bold text-gray-500 uppercase tracking-wider mb-4">
                      Alternative Option
                    </div>
                    <h3 className={`text-6xl font-bold tracking-tight ${
                      result.ranking[1] === 'Solar' ? 'text-orange-600' : 'text-blue-600'
                    }`}>
                      {result.ranking[1]}
                    </h3>
                  </div>
                  <div className="text-right">
                    <div className={`text-5xl font-bold ${
                      result.ranking[1] === 'Solar' ? 'text-orange-600' : 'text-blue-600'
                    }`}>
                      {result.scores[result.ranking[1] as 'Solar' | 'Wind']}
                    </div>
                    <div className="text-sm text-gray-600 font-semibold mt-1">SCORE</div>
                  </div>
                </div>
                <p className="text-gray-300 text-base leading-relaxed">{result.secondary_explanation}</p>
              </div>
            </div>

            {/* Metrics Section */}
            <div className="bg-gray-900/50 border border-gray-800 rounded-3xl p-10">
              <h3 className="text-xs font-bold text-gray-400 uppercase tracking-wider mb-8">
                Environmental Data Points
              </h3>
              <div className="grid md:grid-cols-4 gap-6">
                <div className="bg-black border border-gray-800 rounded-2xl p-6 hover:border-orange-600/50 transition-colors">
                  <div className="text-xs text-gray-500 font-bold uppercase tracking-wider mb-4">Solar Irradiance</div>
                  <div className="text-5xl font-bold text-orange-500 mb-3">{result.features.solar_irradiance}</div>
                  <div className="text-xs text-gray-600 font-medium">kWh/m²/day</div>
                </div>

                <div className="bg-black border border-gray-800 rounded-2xl p-6 hover:border-blue-600/50 transition-colors">
                  <div className="text-xs text-gray-500 font-bold uppercase tracking-wider mb-4">Wind Speed</div>
                  <div className="text-5xl font-bold text-blue-500 mb-3">{result.features.wind_speed}</div>
                  <div className="text-xs text-gray-600 font-medium">m/s</div>
                </div>

                <div className="bg-black border border-gray-800 rounded-2xl p-6 hover:border-emerald-600/50 transition-colors">
                  <div className="text-xs text-gray-500 font-bold uppercase tracking-wider mb-4">Temperature</div>
                  <div className="text-5xl font-bold text-emerald-500 mb-3">{result.features.temperature}</div>
                  <div className="text-xs text-gray-600 font-medium">°C</div>
                </div>

                <div className="bg-black border border-gray-800 rounded-2xl p-6 hover:border-violet-600/50 transition-colors">
                  <div className="text-xs text-gray-500 font-bold uppercase tracking-wider mb-4">Cloud Proxy</div>
                  <div className="text-5xl font-bold text-violet-500 mb-3">{result.features.cloud_proxy}</div>
                  <div className="text-xs text-gray-600 font-medium">mm</div>
                </div>
              </div>
            </div>

            {/* Metadata */}
            <div className="flex items-center justify-between px-6 py-4 bg-gray-900/30 border border-gray-800 rounded-2xl">
              <div className="flex gap-8 text-sm">
                <div>
                  <span className="text-gray-500 font-medium">Data Source:</span>{' '}
                  <span className="text-gray-400">{result.data_source}</span>
                </div>
                <div>
                  <span className="text-gray-500 font-medium">Coordinates:</span>{' '}
                  <span className="text-gray-400">{latitude}°, {longitude}°</span>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Empty State */}
        {!result && !loading && (
          <div className="text-center py-20">
            <div className="inline-flex items-center justify-center w-20 h-20 bg-gradient-to-br from-blue-600/20 to-purple-600/20 rounded-2xl mb-6">
              <svg className="w-10 h-10 text-blue-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
              </svg>
            </div>
            <p className="text-gray-500 text-lg font-medium">Enter coordinates to begin analysis</p>
          </div>
        )}
      </main>
    </div>
  );
}
