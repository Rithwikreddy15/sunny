import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class PaymentService {
  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) {}

  submitPaymentProof(formData: FormData) {
    return this.http.post(`${this.baseUrl}/payments/submit`, formData);
  }

  getPayments(studentId?: number, registrationId?: number, status?: string) {
    const params: string[] = [];
    if (studentId) {
      params.push(`student_id=${studentId}`);
    }
    if (registrationId) {
      params.push(`registration_id=${registrationId}`);
    }
    if (status) {
      params.push(`payment_status=${encodeURIComponent(status)}`);
    }
    const query = params.length ? `?${params.join('&')}` : '';
    return this.http.get(`${this.baseUrl}/payments${query}`);
  }

  getPayment(paymentId: number) {
    return this.http.get(`${this.baseUrl}/payments/${paymentId}`);
  }

  verifyPayment(paymentId: number, action: string, adminRemarks: string) {
    return this.http.put(`${this.baseUrl}/payments/${paymentId}/verify`, {
      action,
      admin_remarks: adminRemarks
    });
  }

  downloadReceipt(paymentId: number) {
    return this.http.get(`${this.baseUrl}/payments/${paymentId}/receipt`, { responseType: 'blob' });
  }
}
