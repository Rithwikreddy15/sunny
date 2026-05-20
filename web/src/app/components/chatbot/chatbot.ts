import { Component, ElementRef, ViewChild } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-chatbot',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './chatbot.html',
  styleUrl: './chatbot.css'
})
export class ChatbotComponent {
  isOpen = false;
  query = '';
  messages: { text: string, sender: 'user' | 'bot' }[] = [
    { text: 'Hello! I am your AI assistant. Need help registering for a course or uploading your documents?', sender: 'bot' }
  ];

  @ViewChild('scrollMe') private myScrollContainer!: ElementRef;

  constructor(private http: HttpClient) {}

  toggleChat() {
    this.isOpen = !this.isOpen;
  }

  sendMessage() {
    if (!this.query.trim()) return;

    const userMessage = this.query;
    this.messages.push({ text: userMessage, sender: 'user' });
    this.query = '';
    this.scrollToBottom();

    this.http.post(`http://127.0.0.1:5000/api/chatbot/ask`, { query: userMessage }).subscribe({
      next: (res: any) => {
        this.messages.push({ text: res.answer, sender: 'bot' });
        this.scrollToBottom();
      },
      error: () => {
        this.messages.push({ text: "Sorry, I am having trouble connecting to the server.", sender: 'bot' });
        this.scrollToBottom();
      }
    });
  }

  scrollToBottom(): void {
    setTimeout(() => {
      try {
        this.myScrollContainer.nativeElement.scrollTop = this.myScrollContainer.nativeElement.scrollHeight;
      } catch(err) { }
    }, 100);
  }
}
