/**
 * EduTrack - Student Record Management System
 * Core Client-side Scripts
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Theme Management (Dark / Light)
  const themeToggleBtn = document.getElementById('themeToggleBtn');
  const savedTheme = localStorage.getItem('edutrack_theme') || 'light';
  
  document.documentElement.setAttribute('data-theme', savedTheme);
  updateThemeIcon(savedTheme);

  if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', () => {
      const currentTheme = document.documentElement.getAttribute('data-theme');
      const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', newTheme);
      localStorage.setItem('edutrack_theme', newTheme);
      updateThemeIcon(newTheme);
    });
  }

  function updateThemeIcon(theme) {
    if (!themeToggleBtn) return;
    themeToggleBtn.innerHTML = theme === 'dark' ? '☀️' : '🌙';
    themeToggleBtn.setAttribute('title', `Switch to ${theme === 'dark' ? 'Light' : 'Dark'} Mode`);
  }

  // 2. Mobile Sidebar Toggle
  const sidebar = document.getElementById('sidebar');
  const sidebarToggleBtn = document.getElementById('sidebarToggleBtn');
  
  if (sidebarToggleBtn && sidebar) {
    sidebarToggleBtn.addEventListener('click', () => {
      sidebar.classList.toggle('open');
    });
  }

  // 3. Image Upload Live Preview
  const photoInput = document.getElementById('student_photo_input');
  const photoPreview = document.getElementById('student_photo_preview');
  
  if (photoInput && photoPreview) {
    photoInput.addEventListener('change', (e) => {
      const file = e.target.files[0];
      if (file) {
        const reader = new FileReader();
        reader.onload = (event) => {
          photoPreview.src = event.target.result;
          photoPreview.style.display = 'block';
        };
        reader.readAsDataURL(file);
      }
    });
  }

  // 4. Modal Open / Close Controller
  window.openModal = function(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
      modal.classList.add('active');
    }
  };

  window.closeModal = function(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
      modal.classList.remove('active');
    }
  };

  // Close modals when clicking backdrop
  document.querySelectorAll('.modal-backdrop').forEach(modal => {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) {
        modal.classList.remove('active');
      }
    });
  });

  // 5. Demo Account Auto-Fill in Login Page
  window.fillDemoCredentials = function(role) {
    const usernameInput = document.getElementById('id_username');
    const passwordInput = document.getElementById('id_password');
    const demoRoleInput = document.getElementById('id_demo_role');
    const loginForm = document.getElementById('loginForm');

    if (role === 'admin') {
      if (usernameInput) usernameInput.value = 'admin';
      if (passwordInput) passwordInput.value = 'admin123';
    } else if (role === 'teacher') {
      if (usernameInput) usernameInput.value = 'teacher';
      if (passwordInput) passwordInput.value = 'teacher123';
    } else if (role === 'student') {
      if (usernameInput) usernameInput.value = 'student_user';
      if (passwordInput) passwordInput.value = 'student123';
    }

    if (demoRoleInput) {
      demoRoleInput.value = role;
    }

    // Auto submit demo login for seamless testing
    if (loginForm) {
      loginForm.submit();
    }
  };

  // 6. Fee Pay Modal Data Population
  window.openPaymentModal = function(feeId, invoiceNo, studentName, dueBalance) {
    const modal = document.getElementById('feePaymentModal');
    const form = document.getElementById('feePaymentForm');
    const invoiceSpan = document.getElementById('modalInvoiceNo');
    const studentSpan = document.getElementById('modalStudentName');
    const dueSpan = document.getElementById('modalDueBalance');
    const amountInput = document.getElementById('modalPayAmount');

    if (modal && form) {
      form.action = `/fees/${feeId}/pay/`;
      if (invoiceSpan) invoiceSpan.innerText = invoiceNo;
      if (studentSpan) studentSpan.innerText = studentName;
      if (dueSpan) dueSpan.innerText = `₹${parseFloat(dueBalance).toFixed(2)}`;
      if (amountInput) amountInput.value = parseFloat(dueBalance).toFixed(2);
      modal.classList.add('active');
    }
  };

  // 7. Auto-dismiss alerts after 5 seconds
  const alerts = document.querySelectorAll('.alert');
  if (alerts.length > 0) {
    setTimeout(() => {
      alerts.forEach(alert => {
        alert.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        alert.style.opacity = '0';
        alert.style.transform = 'translateY(-10px)';
        setTimeout(() => alert.remove(), 500);
      });
    }, 5000);
  }
});
