import { DashboardHeader } from '@/components/dashboard-header';
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import { agentEvents } from '@/lib/data';

export default function AgentEventsPage() {
  return (
    <div className="flex min-h-svh w-full flex-col">
      <DashboardHeader title="Agent Event Tracking" />
      <main className="flex-1 space-y-4 p-4 md:p-8">
        <Card>
          <CardHeader>
            <CardTitle>Agent Event Log</CardTitle>
            <CardDescription>
              An audit trail of every event, notification, and decision made by
              the AI agent.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead className="w-[200px]">Timestamp</TableHead>
                  <TableHead>Trigger</TableHead>
                  <TableHead>Action Taken</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {agentEvents.map((event, index) => (
                  <TableRow key={index}>
                    <TableCell className="font-mono text-xs">
                      {event.timestamp}
                    </TableCell>
                    <TableCell className="font-medium">{event.trigger}</TableCell>
                    <TableCell className="text-muted-foreground">{event.action}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </CardContent>
        </Card>
      </main>
    </div>
  );
}
