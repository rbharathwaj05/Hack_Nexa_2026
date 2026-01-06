'use server';

import { detectAnomalies } from '@/ai/flows/detect-anomalies';
import { autonomousChatbot } from '@/ai/flows/autonomous-chatbot';

export async function runAnomalyDetection(
  deliveryData: string,
  salesData: string
) {
  try {
    const result = await detectAnomalies({ deliveryData, salesData });
    return { success: true, ...result };
  } catch (error) {
    console.error(error);
    return { success: false, anomaliesDetected: false, anomalyDescriptions: ['An unexpected error occurred.'] };
  }
}

export async function getChatbotResponse(
  userQuery: string,
  pastConversation: string,
) {
    try {
        const result = await autonomousChatbot({ userQuery, pastConversation });
        return { success: true, ...result };
    } catch (error) {
        console.error(error);
        return { success: false, response: "I'm sorry, I encountered an error. Please try again." };
    }
}
