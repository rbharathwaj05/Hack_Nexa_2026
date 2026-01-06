/**
 * FROGSS Backend API Client
 * Handles all API calls to the FastAPI backend
 */

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://127.0.0.1:8000';

export interface MessageRequest {
  customer_id: string;
  message: string;
}

export interface MessageResponse {
  action: string;
  reason: string;
  intent?: string;
  confidence?: number;
  gemini_response?: string | null;
}

export interface SalesReport {
  period: string;
  total_revenue: number;
  total_orders: number;
  products: Array<{
    product_id: string;
    product_name: string;
    quantity_sold: number;
    revenue: number;
  }>;
}

/**
 * Send message to chatbot API
 */
export async function sendChatMessage(customerId: string, message: string): Promise<MessageResponse> {
  const response = await fetch(`${API_BASE_URL}/message`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      customer_id: customerId,
      message: message,
    }),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`API error: ${response.status} - ${errorText}`);
  }

  return response.json();
}

/**
 * Get weekly sales report
 */
export async function getWeeklySales(weeksBack: number = 4): Promise<SalesReport> {
  const response = await fetch(`${API_BASE_URL}/sales/weekly?weeks_back=${weeksBack}`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch weekly sales: ${response.status}`);
  }

  return response.json();
}

/**
 * Get monthly sales report
 */
export async function getMonthlySales(monthsBack: number = 12): Promise<SalesReport> {
  const response = await fetch(`${API_BASE_URL}/sales/monthly?months_back=${monthsBack}`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch monthly sales: ${response.status}`);
  }

  return response.json();
}

/**
 * Get yearly sales report
 */
export async function getYearlySales(yearsBack: number = 3): Promise<SalesReport> {
  const response = await fetch(`${API_BASE_URL}/sales/yearly?years_back=${yearsBack}`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch yearly sales: ${response.status}`);
  }

  return response.json();
}

/**
 * Get top products
 */
export async function getTopProducts(limit: number = 10): Promise<any[]> {
  const response = await fetch(`${API_BASE_URL}/sales/top-products?limit=${limit}`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch top products: ${response.status}`);
  }

  const data = await response.json();
  return data.products || [];
}

/**
 * Get customer service greeting
 */
export async function getGreeting(customerId: string): Promise<string> {
  const response = await fetch(`${API_BASE_URL}/customer-service/greeting?customer_id=${customerId}`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    return 'Hello! How may I help you?';
  }

  const data = await response.json();
  return data.greeting || 'Hello! How may I help you?';
}

