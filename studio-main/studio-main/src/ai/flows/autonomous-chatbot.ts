'use server';
/**
 * @fileOverview An autonomous chatbot integrated with FROGSS backend.
 * Provides real sales data and AI customer service.
 */

import { ai } from '@/ai/genkit';
import { z } from 'genkit';

const AutonomousChatbotInputSchema = z.object({
  userQuery: z.string().describe('The query from the user.'),
  deliveryInfo: z.string().optional().describe('Delivery information associated with the user.'),
  pastConversation: z.string().optional().describe('The past conversation history.'),
});
export type AutonomousChatbotInput = z.infer<typeof AutonomousChatbotInputSchema>;

const AutonomousChatbotOutputSchema = z.object({
  response: z.string().describe('The response from the chatbot to the user.'),
});
export type AutonomousChatbotOutput = z.infer<typeof AutonomousChatbotOutputSchema>;

// FROGSS API Integration
const FROGSS_API = 'http://localhost:8000';

async function fetchFromFROGSS(endpoint: string): Promise<any> {
  try {
    console.log(`Fetching from FROGSS: ${FROGSS_API}${endpoint}`);
    const response = await fetch(`${FROGSS_API}${endpoint}`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
      cache: 'no-store',
    });

    if (!response.ok) {
      console.error(`FROGSS API error: ${response.status} ${response.statusText}`);
      return null;
    }

    const data = await response.json();
    console.log('FROGSS API response:', data);
    return data;
  } catch (error) {
    console.error('Error fetching from FROGSS:', error);
    return null;
  }
}

export async function autonomousChatbot(input: AutonomousChatbotInput): Promise<AutonomousChatbotOutput> {
  const query = input.userQuery.toLowerCase().trim();

  console.log('Chatbot received query:', query);

  // Handle sales report requests
  if (query.includes('sales') || query.includes('report') || query.includes('revenue') || query.includes('today')) {
    console.log('Detected sales query');

    const period = query.includes('monthly') ? 'monthly' :
      query.includes('yearly') ? 'yearly' : 'weekly';

    const salesData = await fetchFromFROGSS(`/sales/${period}`);

    if (salesData && salesData.total_revenue !== undefined) {
      const formatCurrency = (value: number) => {
        return new Intl.NumberFormat('en-IN', {
          style: 'currency',
          currency: 'INR',
          maximumFractionDigits: 0,
        }).format(value);
      };

      return {
        response: `📊 **${period.charAt(0).toUpperCase() + period.slice(1)} Sales Report**\n\n` +
          `💰 **Total Revenue:** ${formatCurrency(salesData.total_revenue)}\n` +
          `🛒 **Total Orders:** ${salesData.total_orders?.toLocaleString() || 'N/A'}\n` +
          `📦 **Total Quantity:** ${salesData.total_quantity?.toLocaleString() || 'N/A'}\n` +
          `📈 **Average Order Value:** ${formatCurrency(salesData.avg_order_value || 0)}\n\n` +
          `📅 **Period:** ${salesData.period || period}\n\n` +
          `Would you like to see a different period? Just ask for "monthly" or "yearly" reports!`
      };
    } else {
      return {
        response: `I'm having trouble fetching the sales data right now. This could be because:\n\n` +
          `1. The FROGSS backend might not be running on http://localhost:8000\n` +
          `2. The sales data might not be loaded yet\n\n` +
          `Please make sure the FROGSS backend is running and try again!`
      };
    }
  }

  // Handle greetings
  if (query.includes('hi') || query.includes('hello') || query.includes('hey')) {
    console.log('Detected greeting');

    const greeting = await fetchFromFROGSS('/customer-service/greeting?customer_name=Customer&gender=Male');

    if (greeting && greeting.greeting) {
      return {
        response: `${greeting.greeting}\n\n` +
          `I'm your FROGSS AI assistant! I can help you with:\n\n` +
          `📊 **Sales Reports** - Ask for "sales report", "monthly sales", or "yearly revenue"\n` +
          `📦 **Order Information** - Track orders and deliveries\n` +
          `💬 **Customer Service** - Get help with your inquiries\n\n` +
          `What would you like to know?`
      };
    }
  }

  // For other queries, use Genkit AI with context about FROGSS
  console.log('Using Genkit AI for general query');

  try {
    const result = await autonomousChatbotFlow({
      userQuery: input.userQuery,
      deliveryInfo: input.deliveryInfo,
      pastConversation: input.pastConversation,
    });
    return result;
  } catch (error) {
    console.error('Genkit AI error:', error);
    return {
      response: `I'm here to help! I can provide:\n\n` +
        `📊 Sales reports (try: "show me the sales report")\n` +
        `📈 Revenue analysis (try: "what's the monthly revenue?")\n` +
        `📦 Order information\n\n` +
        `What would you like to know?`
    };
  }
}

const prompt = ai.definePrompt({
  name: 'autonomousChatbotPrompt',
  input: { schema: AutonomousChatbotInputSchema },
  output: { schema: AutonomousChatbotOutputSchema },
  prompt: `You are an AI assistant for FROGSS e-commerce system.
  You help with customer inquiries, order tracking, and provide insights.
  
  {% if deliveryInfo %}Delivery Information: {{deliveryInfo}}{% endif %}
  {% if pastConversation %}Past Conversation: {{pastConversation}}{% endif %}
  
  User Query: {{userQuery}}
  
  Provide helpful, concise responses about orders, deliveries, and customer service.
  If asked about sales or reports, suggest they ask specifically for "sales report".
  
  Response:`,
});

const autonomousChatbotFlow = ai.defineFlow(
  {
    name: 'autonomousChatbotFlow',
    inputSchema: AutonomousChatbotInputSchema,
    outputSchema: AutonomousChatbotOutputSchema,
  },
  async input => {
    const { output } = await prompt(input);
    return output!;
  }
);
