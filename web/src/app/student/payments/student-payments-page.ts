import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { AdmissionApplicationService } from '../../services/admission-application';
import { PaymentService } from '../../services/payment';

@Component({
  selector: 'app-student-payments-page',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './student-payments-page.html',
  styleUrl: './student-payments-page.css'
})
export class StudentPaymentsPage implements OnInit {
  studentId: number | null = null;
  registrations: any[] = [];
  selectedRegistration: any = null;
  paymentStatus = '';
  transactionId = '';
  paymentMethod = 'UPI';
  amountPaid: number | null = null;
  remarks = '';
  message = '';
  errorMessage = '';
  paymentHistory: any[] = [];

  bankDetails = {
    bankName: 'IDFC FIRST BANK',
    accountHolder: 'ONLINE COURSE REGISTRATION',
    accountNumber: '123456789012',
    ifsc: 'IDFB0001234'
  };

  upiDetails = {
    upiId: 'onlinecourse@idfcbank'
  };

  constructor(
    private applicationService: AdmissionApplicationService,
    private paymentService: PaymentService
  ) {}

  ngOnInit(): void {
    if (typeof window !== 'undefined') {
      const raw = window.localStorage.getItem('cams_user');
      if (raw) {
        const user = JSON.parse(raw);
        if (user.role === 'student') {
          this.studentId = user.id;
          this.loadRegistrations(user.id);
          this.loadPaymentHistory(user.id);
        }
      }
    }
  }

  loadRegistrations(studentId: number) {
    this.applicationService.getApplications(studentId).subscribe({
      next: (res: any) => {
        this.registrations = Array.isArray(res) ? res : [];
        this.selectedRegistration = this.registrations.find((item: any) =>
          item.registration_status === 'Approved - Payment Pending' ||
          item.registration_status === 'Payment Submitted'
        ) || this.registrations[0] || null;
        this.updateSelectedPaymentState();
      },
      error: () => {
        this.errorMessage = 'Unable to load your registrations.';
      }
    });
  }

  loadPaymentHistory(studentId: number) {
    this.paymentService.getPayments(studentId).subscribe({
      next: (res: any) => {
        this.paymentHistory = Array.isArray(res) ? res : [];
      }
    });
  }

  updateSelectedPaymentState() {
    if (!this.selectedRegistration) {
      this.paymentStatus = 'No registration selected';
      return;
    }
    this.paymentStatus = this.selectedRegistration.registration_status || 'Unknown';
    this.amountPaid = this.selectedRegistration.course_fee || null;
  }

  selectRegistration(registration: any) {
    this.selectedRegistration = registration;
    this.updateSelectedPaymentState();
    this.errorMessage = '';
    this.message = '';
  }

  canSubmitPayment(): boolean {
    return !!this.selectedRegistration && (
      this.selectedRegistration.registration_status === 'Approved - Payment Pending' ||
      this.selectedRegistration.registration_status === 'Payment Submitted'
    );
  }

  submitPayment() {
    this.errorMessage = '';
    this.message = '';

    if (!this.selectedRegistration) {
      this.errorMessage = 'Please select a registration first.';
      return;
    }
    if (!this.transactionId.trim()) {
      this.errorMessage = 'Transaction ID is required.';
      return;
    }
    if (!this.amountPaid || this.amountPaid <= 0) {
      this.errorMessage = 'Amount paid must be greater than zero.';
      return;
    }

    const formData = new FormData();
    formData.append('student_id', String(this.studentId));
    formData.append('registration_id', String(this.selectedRegistration.id));
    formData.append('transaction_id', this.transactionId.trim());
    formData.append('payment_method', this.paymentMethod);
    formData.append('amount_paid', String(this.amountPaid));
    formData.append('remarks', this.remarks);

    const inputElement = document.querySelector<HTMLInputElement>('#paymentScreenshot');
    const file = inputElement?.files?.[0];
    if (!file) {
      this.errorMessage = 'Payment screenshot is required.';
      return;
    }
    if (file.size > 2 * 1024 * 1024) {
      this.errorMessage = 'Screenshot must be 2MB or smaller.';
      return;
    }
    const ext = file.name.split('.').pop()?.toLowerCase();
    if (!ext || !['jpg', 'jpeg', 'png', 'pdf'].includes(ext)) {
      this.errorMessage = 'Only JPG, PNG, or PDF files are allowed.';
      return;
    }

    formData.append('screenshot', file);

    this.paymentService.submitPaymentProof(formData).subscribe({
      next: (res: any) => {
        this.message = res.message || 'Payment submitted successfully';
        this.loadRegistrations(this.studentId!);
        this.loadPaymentHistory(this.studentId!);
      },
      error: (error) => {
        this.errorMessage = error.error?.message || 'Failed to submit payment proof';
      }
    });
  }

  downloadReceipt(payment: any) {
    if (!payment || !payment.id) {
      return;
    }
    this.paymentService.downloadReceipt(payment.id).subscribe({
      next: (blob: Blob) => {
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `PaymentReceipt_${payment.id}.pdf`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        window.URL.revokeObjectURL(url);
      },
      error: () => {
        this.errorMessage = 'Unable to download payment receipt.';
      }
    });
  }
}
