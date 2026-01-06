'use client';

import { useState, useRef, useEffect } from 'react';
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardFooter, CardHeader } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { cn } from '@/lib/utils';
import { DashboardHeader } from '@/components/dashboard-header';
import { Loader2, Send } from 'lucide-react';
import { ScrollArea } from '@/components/ui/scroll-area';
import { sendChatMessage, getGreeting } from '@/lib/api';
import { useVoice } from '@/hooks/use-voice';

interface Message {
  id: number;
  text: string;
  sender: 'user' | 'bot';
}

export default function ChatbotPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [customerId] = useState<string>('CUST001'); // Default customer ID
  const scrollAreaRef = useRef<HTMLDivElement>(null);
  const { speak } = useVoice();

  // Initialize with greeting
  useEffect(() => {
    const initializeChat = async () => {
      try {
        const greeting = await getGreeting(customerId);
        setMessages([{
          id: 1,
          text: greeting,
          sender: 'bot',
        }]);
        // Automatically speak the greeting
        speak(greeting);
      } catch (error) {
        console.error('Error fetching greeting:', error);
        setMessages([{
          id: 1,
          text: 'Hello! I am your autonomous agent. How can I assist you with your orders or provide insights today?',
          sender: 'bot',
        }]);
      }
    };
    initializeChat();
  }, [customerId, speak]);

  useEffect(() => {
    if (scrollAreaRef.current) {
        const viewport = scrollAreaRef.current.querySelector('div[data-radix-scroll-area-viewport]');
        if (viewport) {
            viewport.scrollTop = viewport.scrollHeight;
        }
    }
  }, [messages]);

  const handleSendMessage = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMessage = input.trim();
    const newUserMessage: Message = {
      id: Date.now(),
      text: userMessage,
      sender: 'user',
    };
    setMessages((prev) => [...prev, newUserMessage]);
    setInput('');
    setIsLoading(true);

    try {
      // Call FROGSS backend API
      const result = await sendChatMessage(customerId, userMessage);
      
      // Use Gemini response if available, otherwise use the action/reason
      const botResponseText = result.gemini_response || 
                             result.reason || 
                             `Action: ${result.action}. ${result.reason || 'I understand your request.'}`;
      
      const newBotMessage: Message = {
        id: Date.now() + 1,
        text: botResponseText,
        sender: 'bot',
      };
      setMessages((prev) => [...prev, newBotMessage]);
      
      // Automatically speak the bot's response
      speak(botResponseText);
    } catch (error) {
      console.error('Error sending message:', error);
      const errorMessage: Message = {
        id: Date.now() + 1,
        text: 'I apologize, but I encountered an error. Please try again.',
        sender: 'bot',
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex h-svh w-full flex-col">
      <DashboardHeader title="Autonomous Chatbot" />
      <main className="flex-1 p-4 md:p-8 flex">
        <Card className="flex flex-col w-full">
            <CardHeader></CardHeader>
            <CardContent className="flex-1">
                <ScrollArea className="h-[55vh] w-full pr-4" ref={scrollAreaRef}>
                    <div className="space-y-6">
                    {messages.map((message) => (
                        <div
                        key={message.id}
                        className={cn(
                            'flex items-start gap-3',
                            message.sender === 'user' && 'flex-row-reverse'
                        )}
                        >
                        <Avatar>
                            <AvatarImage
                            src={
                                message.sender === 'bot'
                                ? '/bot-avatar.png'
                                : 'https://picsum.photos/seed/user/40/40'
                            }
                            />
                            <AvatarFallback>
                            {message.sender === 'bot' ? 'AI' : 'U'}
                            </AvatarFallback>
                        </Avatar>
                        <div
                            className={cn(
                            'max-w-md rounded-lg p-3 text-sm shadow-sm',
                            message.sender === 'user'
                                ? 'bg-primary text-primary-foreground'
                                : 'bg-card'
                            )}
                        >
                            {message.text}
                        </div>
                        </div>
                    ))}
                    {isLoading && (
                         <div className="flex items-start gap-3">
                         <Avatar>
                           <AvatarFallback>AI</AvatarFallback>
                         </Avatar>
                         <div className="max-w-xs rounded-lg p-3 text-sm shadow-sm bg-card flex items-center">
                            <Loader2 className="h-4 w-4 animate-spin text-muted-foreground" />
                         </div>
                       </div>
                    )}
                    </div>
                </ScrollArea>
            </CardContent>
            <CardFooter>
                <form onSubmit={handleSendMessage} className="flex w-full items-center gap-2">
                    <Input
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        placeholder="Ask about deliveries, sales, or performance..."
                        disabled={isLoading}
                    />
                    <Button type="submit" size="icon" disabled={isLoading || !input.trim()}>
                        <Send className="h-4 w-4" />
                    </Button>
                </form>
            </CardFooter>
        </Card>
      </main>
    </div>
  );
}
