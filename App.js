import React, { useState } from 'react';

export default function App() {
  const [humanQuery, setHumanQuery] = useState('');
  const [translation, setTranslation] = useState('');
  const [speciesSignal, setSpeciesSignal] = useState('');
  const [loadingTranslate, setLoadingTranslate] = useState(false);
  const [loadingSignal, setLoadingSignal] = useState(false);

  async function handleTranslate() {
    setLoadingTranslate(true);
    const response = await fetch('http://localhost:8000/translate_species', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        audio_features: [0.5, 0.7, 0.6],
        bioelectric_features: [0.4, 0.3, 0.8],
        environment_features: [0.9, 0.1, 0.2],
        human_query: humanQuery,
      }),
    });
    const data = await response.json();
    setTranslation(data.translation);
    setLoadingTranslate(false);
  }

  async function handleGenerateSignal() {
    setLoadingSignal(true);
    const response = await fetch('http://localhost:8000/generate_species_signal', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ human_query: humanQuery }),
    });
    const data = await response.json();
    setSpeciesSignal(data.species_signal);
    setLoadingSignal(false);
  }

  return (
    <div style={{ padding: 20, fontFamily: 'Arial, sans-serif' }}>
      <h1>NeuroWeave Demo</h1>
      <textarea
        rows={4}
        cols={60}
        placeholder="Type a message to communicate with species..."
        value={humanQuery}
        onChange={e => setHumanQuery(e.target.value)}
      />
      <br />
      <button onClick={handleTranslate} disabled={loadingTranslate || !humanQuery.trim()}>
        {loadingTranslate ? 'Translating...' : 'Translate Species Signals → Human'}
      </button>
      <button
        onClick={handleGenerateSignal}
        disabled={loadingSignal || !humanQuery.trim()}
        style={{ marginLeft: 15 }}
      >
        {loadingSignal ? 'Generating...' : 'Generate Species Signal ← Human'}
      </button>

      <h2>Translation Output:</h2>
      <pre style={{ backgroundColor: '#f4f4f4', padding: 10, minHeight: 80 }}>{translation}</pre>

      <h2>Species Signal Output:</h2>
      <pre style={{ backgroundColor: '#f4f4f4', padding: 10, minHeight: 80 }}>{speciesSignal}</pre>
    </div>
  );
}
