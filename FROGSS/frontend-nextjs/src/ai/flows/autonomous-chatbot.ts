'use server';
/**
 * @fileOverview An autonomous chatbot that manages customer interactions and delivery inquiries.
 *
 * - autonomousChatbot - A function that handles the chatbot interactions.
 * - AutonomousChatbotInput - The input type for the autonomousChatbot function.
 * - AutonomousChatbotOutput - The return type for the autonomousChatbot function.
 */

import {ai} from '@/ai/genkit';
import {z} from 'genkit';

const AutonomousChatbotInputSchema = z.object({
  userQuery: z.string().describe('The query from the user.'),
  deliveryInfo: z.string().optional().describe('Delivery information associated with the user, such as tracking numbers or order IDs.'),
  pastConversation: z.string().optional().describe('The past conversation history with the user.'),
});
export type AutonomousChatbotInput = z.infer<typeof AutonomousChatbotInputSchema>;

const AutonomousChatbotOutputSchema = z.object({
  response: z.string().describe('The response from the chatbot to the user.'),
});
export type AutonomousChatbotOutput = z.infer<typeof AutonomousChatbotOutputSchema>;

export async function autonomousChatbot(input: AutonomousChatbotInput): Promise<AutonomousChatbotOutput> {
  return autonomousChatbotFlow(input);
}

const prompt = ai.definePrompt({
  name: 'autonomousChatbotPrompt',
  input: {schema: AutonomousChatbotInputSchema},
  output: {schema: AutonomousChatbotOutputSchema},
  prompt: `You are an autonomous chatbot designed to manage customer interactions and delivery inquiries.
  You have access to delivery information and past conversation history to provide data-driven insights without human intervention.

  {% if deliveryInfo %}Delivery Information: {{deliveryInfo}}{% endif %}
  {% if pastConversation %}Past Conversation: {{pastConversation}}{% endif %}

  User Query: {{userQuery}}

  Response:`,
});

const autonomousChatbotFlow = ai.defineFlow(
  {
    name: 'autonomousChatbotFlow',
    inputSchema: AutonomousChatbotInputSchema,
    outputSchema: AutonomousChatbotOutputSchema,
  },
  async input => {
    const {output} = await prompt(input);
    return output!;
  }
);
