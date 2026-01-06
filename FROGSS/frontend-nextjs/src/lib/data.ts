import type { Product } from './types';

export const products: Product[] = [
  { id: 'p1', name: 'Quantum Watch', priceInr: 25000, image: 'product-1' },
  { id: 'p2', name: 'Nova Headphones', priceInr: 12000, image: 'product-2' },
  { id: 'p3', name: 'Aura Smart Ring', priceInr: 18000, image: 'product-3' },
  { id: 'p4', name: 'Echo Smart Speaker', priceInr: 8000, image: 'product-4' },
];

export const salesData = [
  { date: '2024-05-01', sales: 40000 },
  { date: '2024-05-02', sales: 45000 },
  { date: '2024-05-03', sales: 52000 },
  { date: '2024-05-04', sales: 48000 },
  { date: '2024-05-05', sales: 55000 },
  { date: '2024-05-06', sales: 60000 },
  { date: '2024-05-07', sales: 58000 },
];

export const salesByProductData = [
  { name: 'Quantum Watch', sales: 150 },
  { name: 'Nova Headphones', sales: 250 },
  { name: 'Aura Smart Ring', sales: 120 },
  { name: 'Echo Smart Speaker', sales: 300 },
];

export const deliveries = [
  {
    id: 'D4523B',
    customer: 'Arjun Verma',
    provider: 'Amazon',
    productIds: ['p1'],
    status: 'IN_TRANSIT',
    steps: [
      { name: 'Order Placed', status: 'complete' },
      { name: 'Shipped', status: 'complete' },
      { name: 'In Transit', status: 'active' },
      { name: 'Delivered', status: 'pending' },
    ],
  },
  {
    id: 'F9871A',
    customer: 'Priya Sharma',
    provider: 'Flipkart',
    productIds: ['p2', 'p4'],
    status: 'DELIVERED',
    steps: [
      { name: 'Order Placed', status: 'complete' },
      { name: 'Shipped', status: 'complete' },
      { name: 'In Transit', status: 'complete' },
      { name: 'Delivered', status: 'complete' },
    ],
  },
  {
    id: 'A3345C',
    customer: 'Rohan Mehta',
    provider: 'Amazon',
    productIds: ['p3'],
    status: 'SHIPPED',
    steps: [
      { name: 'Order Placed', status: 'complete' },
      { name: 'Shipped', status: 'active' },
      { name: 'In Transit', status: 'pending' },
      { name: 'Delivered', status: 'pending' },
    ],
  },
];

export const notifications = [
    {
        id: 1,
        icon: 'AlertTriangle' as const,
        title: 'Revenue Drop > 20%',
        description: 'Weekly revenue dropped by 22% compared to the previous week.',
        time: '5m ago'
    },
    {
        id: 2,
        icon: 'TrendingUp' as const,
        title: 'Sales Spike > 30%',
        description: 'Sales for Nova Headphones are up by 45% today.',
        time: '30m ago'
    },
    {
        id: 3,
        icon: 'Clock' as const,
        title: 'Delivery Delay > SLA',
        description: 'Order D4523B is delayed by 24 hours.',
        time: '2h ago'
    }
];

export const agentEvents = [
    {
        timestamp: '2024-05-24 10:05:14',
        trigger: 'Revenue Drop > 20%',
        action: 'Generated notification for admin review.',
    },
    {
        timestamp: '2024-05-24 09:40:22',
        trigger: 'Sales Spike > 30% for "Nova Headphones"',
        action: 'Generated notification. Suggested re-stocking inventory.',
    },
    {
        timestamp: '2024-05-24 08:15:03',
        trigger: 'Delivery API reported delay for D4523B',
        action: 'Generated proactive notification for customer and admin.',
    },
    {
        timestamp: '2024-05-23 18:30:00',
        trigger: 'User query: "Where is my order?"',
        action: 'Responded with real-time tracking link for order F9871A.',
    },
];

export const deliveryDataJson = JSON.stringify(deliveries.map(d => ({id: d.id, status: d.status})), null, 2);
export const salesDataJson = JSON.stringify(salesByProductData, null, 2);
