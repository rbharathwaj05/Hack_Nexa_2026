'use client';

import { useEffect, useState } from 'react';
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card';
import {
  AlertTriangle,
  BadgeIndianRupee,
  Clock,
  Package,
  TrendingUp,
  Loader2,
} from 'lucide-react';
import { notifications } from '@/lib/data';
import { DashboardHeader } from '@/components/dashboard-header';
import { AnomalyDetector } from '@/components/dashboard/anomaly-detector';
import {
  RevenueChart,
  SalesByProductChart,
} from '@/components/dashboard/charts';
import { getMonthlySales, getTopProducts } from '@/lib/api';

const iconMap = {
  AlertTriangle: AlertTriangle,
  TrendingUp: TrendingUp,
  Clock: Clock,
};

export default function DashboardPage() {
  const [monthlySales, setMonthlySales] = useState<any>(null);
  const [topProducts, setTopProducts] = useState<any[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setIsLoading(true);
        const [monthly, top] = await Promise.all([
          getMonthlySales(12),
          getTopProducts(10),
        ]);
        setMonthlySales(monthly);
        setTopProducts(top);
      } catch (error) {
        console.error('Error fetching dashboard data:', error);
      } finally {
        setIsLoading(false);
      }
    };
    fetchData();
  }, []);

  const totalRevenue = monthlySales?.total_revenue || 0;
  const mostSoldProduct = topProducts.length > 0 ? topProducts[0] : { product_name: 'N/A', quantity_sold: 0 };

  if (isLoading) {
    return (
      <div className="flex min-h-svh w-full flex-col">
        <DashboardHeader title="Dashboard" />
        <main className="flex-1 space-y-4 p-4 md:p-8 flex items-center justify-center">
          <Loader2 className="h-8 w-8 animate-spin text-muted-foreground" />
        </main>
      </div>
    );
  }

  return (
    <div className="flex min-h-svh w-full flex-col">
      <DashboardHeader title="Dashboard" />
      <main className="flex-1 space-y-4 p-4 md:p-8">
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Total Revenue</CardTitle>
              <BadgeIndianRupee className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">
                ₹{totalRevenue.toLocaleString('en-IN')}
              </div>
              <p className="text-xs text-muted-foreground">
                Last 12 months
              </p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">
                Most Sold Product
              </CardTitle>
              <Package className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="truncate text-2xl font-bold">
                {mostSoldProduct.product_name || 'N/A'}
              </div>
              <p className="text-xs text-muted-foreground">
                {mostSoldProduct.quantity_sold || 0} units sold
              </p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">
                Proactive Notifications
              </CardTitle>
              <TrendingUp className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">+{notifications.length}</div>
              <p className="text-xs text-muted-foreground">
                AI-generated alerts
              </p>
            </CardContent>
          </Card>
          <Card className="flex flex-col items-center justify-center bg-transparent shadow-none border-dashed">
            <AnomalyDetector />
          </Card>
        </div>

        <div className="grid grid-cols-1 gap-4 lg:grid-cols-7">
          <div className="lg:col-span-4">
            <RevenueChart data={monthlySales?.products?.map((p: any) => ({
              period: p.month || p.period || '',
              revenue: p.revenue || 0,
            })) || []} />
          </div>
          <div className="lg:col-span-3">
            <SalesByProductChart data={topProducts} />
          </div>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>Notifications</CardTitle>
            <CardDescription>
              Proactive alerts and insights from your AI agent.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {notifications.map((notification) => {
                const Icon = iconMap[notification.icon];
                return (
                  <div
                    key={notification.id}
                    className="flex items-start gap-4"
                  >
                    <div className="flex h-8 w-8 items-center justify-center rounded-full bg-secondary">
                      <Icon className="h-4 w-4 text-muted-foreground" />
                    </div>
                    <div className="flex-1">
                      <p className="font-medium">{notification.title}</p>
                      <p className="text-sm text-muted-foreground">
                        {notification.description}
                      </p>
                    </div>
                    <time className="text-xs text-muted-foreground">
                      {notification.time}
                    </time>
                  </div>
                );
              })}
            </div>
          </CardContent>
        </Card>
      </main>
    </div>
  );
}
