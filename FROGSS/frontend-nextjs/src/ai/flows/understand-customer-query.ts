'use server';

/**
 * @fileOverview A flow to understand customer queries using natural language processing.
 *
 * - understandCustomerQuery - A function that processes customer queries to understand their intent.
 * - UnderstandCustomerQueryInput - The input type for the understandCustomerQuery function.
 * - UnderstandCustomerQueryOutput - The return type for the understandCustomerQuery function.
 */

import {ai} from '@/ai/genkit';
import {z} from 'genkit';

const UnderstandCustomerQueryInputSchema = z.object({
  query: z.string().describe('The customer query to understand.'),
});
export type UnderstandCustomerQueryInput = z.infer<
  typeof UnderstandCustomerQueryInputSchema
>;

const UnderstandCustomerQueryOutputSchema = z.object({
  intent: z.string().describe('The intent of the customer query.'),
  sentiment: z.string().describe('The sentiment of the customer query.'),
});
export type UnderstandCustomerQueryOutput = z.infer<
  typeof UnderstandCustomerQueryOutputSchema
>;

export async function understandCustomerQuery(
  input: UnderstandCustomerQueryInput
): Promise<UnderstandCustomerQueryOutput> {
  return understandCustomerQueryFlow(input);
}

const prompt = ai.definePrompt({
  name: 'understandCustomerQueryPrompt',
  input: {schema: UnderstandCustomerQueryInputSchema},
  output: {schema: UnderstandCustomerQueryOutputSchema},
  prompt: `You are an AI assistant that understands customer queries.
  Analyze the following query to determine the intent and sentiment.

  Query: {{{query}}}

  Intent: 
  Sentiment: `,
});

const understandCustomerQueryFlow = ai.defineFlow(
  {
    name: 'understandCustomerQueryFlow',
    inputSchema: UnderstandCustomerQueryInputSchema,
    outputSchema: UnderstandCustomerQueryOutputSchema,
  },
  async input => {
    const {output} = await prompt(input);
    return output!;
  }
);
