'use server';

/**
 * @fileOverview This file defines a Genkit flow for detecting anomalies in deliveries and sales trends.
 *
 * It includes:
 * - `detectAnomalies`: The main function to trigger the anomaly detection flow.
 * - `DetectAnomaliesInput`: The input type for the anomaly detection, including delivery and sales data.
 * - `DetectAnomaliesOutput`: The output type, indicating whether anomalies were detected and their descriptions.
 */

import {ai} from '@/ai/genkit';
import {z} from 'genkit';

// Define the input schema for the anomaly detection flow.
const DetectAnomaliesInputSchema = z.object({
  deliveryData: z.string().describe('Historical delivery data, as a JSON string.'),
  salesData: z.string().describe('Historical sales data, as a JSON string.'),
});
export type DetectAnomaliesInput = z.infer<typeof DetectAnomaliesInputSchema>;

// Define the output schema for the anomaly detection flow.
const DetectAnomaliesOutputSchema = z.object({
  anomaliesDetected: z.boolean().describe('Whether anomalies were detected in the data.'),
  anomalyDescriptions: z
    .array(z.string())
    .describe('Descriptions of the detected anomalies.'),
});
export type DetectAnomaliesOutput = z.infer<typeof DetectAnomaliesOutputSchema>;

// Exported function to trigger the anomaly detection flow
export async function detectAnomalies(input: DetectAnomaliesInput): Promise<DetectAnomaliesOutput> {
  return detectAnomaliesFlow(input);
}

// Define the prompt for anomaly detection.
const detectAnomaliesPrompt = ai.definePrompt({
  name: 'detectAnomaliesPrompt',
  input: {schema: DetectAnomaliesInputSchema},
  output: {schema: DetectAnomaliesOutputSchema},
  prompt: `You are an AI assistant specialized in detecting anomalies in business data.

  Analyze the provided delivery and sales data to identify any unusual patterns, trends, or outliers that could indicate problems or opportunities.

  Delivery Data: {{{deliveryData}}}
  Sales Data: {{{salesData}}}

  Based on your analysis, determine if there are any anomalies. If anomalies are detected, provide a brief description of each anomaly.

  Consider anomalies such as:
  - Unexpected delays in delivery times
  - Sudden drops or spikes in sales
  - Unusual product performance compared to historical data

  Return the results in JSON format, indicating whether anomalies were detected and providing descriptions for each anomaly found.
  `,
});

// Define the Genkit flow for anomaly detection.
const detectAnomaliesFlow = ai.defineFlow(
  {
    name: 'detectAnomaliesFlow',
    inputSchema: DetectAnomaliesInputSchema,
    outputSchema: DetectAnomaliesOutputSchema,
  },
  async input => {
    const {output} = await detectAnomaliesPrompt(input);
    return output!;
  }
);
