import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { PaymentService } from '../../services/payment';

@Component({
  selector: 'app-admin-payment-verifications-page',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './admin-payment-verifications-page.html',
  styleUrl: './admin-payment-verifications-page.css'
})
export class AdminPaymentVerificationsPage implements OnInit {
  payments: any[] = [];
  errorMessage = '';
  successMessage = '';

  constructor(private paymentService: PaymentService) {}

  ngOnInit(): void {
    this.loadPayments();
  }

  loadPayments(): void {
    this.paymentService.getPayments(undefined, undefined, 'Pending Verification').subscribe({
      next: (res: any) => {
        this.payments = Array.isArray(res) ? res : [];
      },
      error: () => {
        this.errorMessage = 'Unable to load payment verification requests.';
      }
    });
  }

  verify(payment: any): void {
    const remarks = payment.admin_remarks || '';
    this.paymentService.verifyPayment(payment.id, 'verify', remarks).subscribe({
      next: (res: any) => {
        this.successMessage = res.message || 'Payment verified successfully.';
        this.loadPayments();
      },
      error: (error) => {
        this.errorMessage = error.error?.message || 'Unable to verify payment.';
      }
    });
  }

  reject(payment: any): void {
    const remarks = payment.admin_remarks || '';
    this.paymentService.verifyPayment(payment.id, 'reject', remarks).subscribe({
      next: (res: any) => {
        this.successMessage = res.message || 'Payment rejected successfully.';
        this.loadPayments();
      },
      error: (error) => {
        this.errorMessage = error.error?.message || 'Unable to reject payment.';
      }
    });
  }

  openScreenshot(payment: any): void {
    if (!payment?.screenshot_url) {
      return;
    }
    window.open(payment.screenshot_url, '_blank');
  }
}
