import { config } from 'dotenv';
config();

import '@/ai/flows/understand-customer-query.ts';
import '@/ai/flows/detect-anomalies.ts';
import '@/ai/flows/autonomous-chatbot.ts';