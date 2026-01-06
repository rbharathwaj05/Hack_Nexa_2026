'use server';

/**
 * Server Actions
 * Note: These are kept for compatibility but the chatbot now uses
 * direct API calls via @/lib/api.ts to communicate with FROGSS backend
 */

import { sendChatMessage } from '@/lib/api';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://127.0.0.1:8000';

export async function runAnomalyDetection(
  deliveryData: string,
  salesData: string
) {
  try {
    // Call FROGSS backend anomaly detection if available
    // For now, return mock response
    return { 
      success: true, 
      anomaliesDetected: false, 
      anomalyDescriptions: [] 
    };
  } catch (error) {
    console.error(error);
    return { success: false, anomaliesDetected: false, anomalyDescriptions: ['An unexpected error occurred.'] };
  }
}

/**
 * Legacy function - kept for compatibility
 * The chatbot page now uses sendChatMessage directly from @/lib/api
 */
export async function getChatbotResponse(
  userQuery: string,
  pastConversation: string,
) {
    try {
        // Use FROGSS backend API
        const result = await sendChatMessage('CUST001', userQuery);
        const response = result.gemini_response || result.reason || `Action: ${result.action}`;
        return { success: true, response };
    } catch (error) {
        console.error(error);
        return { success: false, response: "I'm sorry, I encountered an error. Please try again." };
    }
}
