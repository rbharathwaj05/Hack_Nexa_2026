'use client';

import { useEffect, useState } from 'react';

/**
 * Custom hook for text-to-speech functionality
 * Uses browser's Web Speech API with female voice
 */
export function useVoice() {
  const [voices, setVoices] = useState<SpeechSynthesisVoice[]>([]);
  const [isSupported, setIsSupported] = useState(false);
  const [currentUtterance, setCurrentUtterance] = useState<SpeechSynthesisUtterance | null>(null);

  useEffect(() => {
    // Check if browser supports speech synthesis
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      setIsSupported(true);
      loadVoices();
      
      // Chrome loads voices asynchronously
      if (speechSynthesis.onvoiceschanged !== undefined) {
        speechSynthesis.onvoiceschanged = loadVoices;
      }
    }
  }, []);

  const loadVoices = () => {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      const availableVoices = speechSynthesis.getVoices();
      setVoices(availableVoices);
    }
  };

  const getFemaleVoice = (): SpeechSynthesisVoice | null => {
    const femaleKeywords = ['zira', 'hazel', 'susan', 'karen', 'samantha', 'victoria', 'female', 'woman'];
    
    // First try: find voice with female keywords
    for (const voice of voices) {
      const voiceName = voice.name.toLowerCase();
      if (femaleKeywords.some(keyword => voiceName.includes(keyword))) {
        return voice;
      }
    }
    
    // Second try: prefer English female voices
    for (const voice of voices) {
      if (voice.lang.startsWith('en') && voice.gender === 'female') {
        return voice;
      }
    }
    
    // Third try: use English voice (often second voice is female on Windows)
    const enVoices = voices.filter(v => v.lang.startsWith('en'));
    if (enVoices.length > 1) {
      return enVoices[1] || enVoices[0];
    }
    
    return voices[0] || null;
  };

  const speak = (text: string) => {
    if (!isSupported || !text.trim()) return;

    // Cancel any ongoing speech
    speechSynthesis.cancel();

    // Clean text - remove HTML tags and special characters
    const cleanText = text.replace(/<[^>]*>/g, '').replace(/&nbsp;/g, ' ').trim();
    
    if (cleanText.length < 3) return;

    const utterance = new SpeechSynthesisUtterance(cleanText);
    const femaleVoice = getFemaleVoice();

    if (femaleVoice) {
      utterance.voice = femaleVoice;
    }

    // Configure speech properties
    utterance.rate = 0.95;  // Slightly slower for clarity
    utterance.pitch = 1.0;
    utterance.volume = 1.0;
    utterance.lang = 'en-US';

    // Event handlers
    utterance.onend = () => {
      setCurrentUtterance(null);
    };

    utterance.onerror = (e) => {
      console.error('Voice error:', e);
      setCurrentUtterance(null);
    };

    setCurrentUtterance(utterance);
    speechSynthesis.speak(utterance);
  };

  const stop = () => {
    speechSynthesis.cancel();
    setCurrentUtterance(null);
  };

  return {
    speak,
    stop,
    isSupported,
    isSpeaking: currentUtterance !== null,
  };
}

