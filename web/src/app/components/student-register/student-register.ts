import { Component } from '@angular/core';

import { FormsModule } from '@angular/forms';

import { StudentService } from '../../services/student';

@Component({
  selector: 'app-student-register',

  standalone: true,

  imports: [FormsModule],

  templateUrl: './student-register.html',

  styleUrl: './student-register.css'
})

export class StudentRegister {

  studentData = {
    full_name: '',
    email: '',
    phone: '',
    password: '',
    gender: '',
    date_of_birth: '',
    address: '',
    city: '',
    state: '',
    pincode: '',
    school_name_10th: '',
    board_10th: '',
    year_10th: '',
    percentage_10th: '',
    college_name_12th: '',
    board_12th: '',
    year_12th: '',
    percentage_12th: '',
    additional_qualification: ''
  };

  constructor(private studentService: StudentService) {}

  registerStudent() {

    this.studentService
      .registerStudent(this.studentData)
      .subscribe({

        next: (response: any) => {

          console.log(response);

          alert(response.message);

          // RESET FORM
          this.studentData = {
            full_name: '',
            email: '',
            phone: '',
            password: '',
            gender: '',
            date_of_birth: '',
            address: '',
            city: '',
            state: '',
            pincode: '',
            school_name_10th: '',
            board_10th: '',
            year_10th: '',
            percentage_10th: '',
            college_name_12th: '',
            board_12th: '',
            year_12th: '',
            percentage_12th: '',
            additional_qualification: ''
          };

        },

        error: (error) => {

          console.log(error);

          if (error.error.message) {

            alert(error.error.message);

          } else {

            alert('Something went wrong');

          }

        }

      });

  }

}