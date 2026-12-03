const form = document.querySelector('form');
const fullName = document.getElementById("name");
const email = document.getElementById("email");
const phone = document.getElementById("phone");
const subject = document.getElementById("subject");
const message = document.getElementById("message");

function sendEmail() {
  const bodyMessage = `Full Name: ${fullName.value}<br> Email: ${email.value}<br> Phone Number: ${phone.value}<br> Message: ${message.value}`;

  Email.send({
    Host: "smtp.elasticemail.com",
    Username: "klevissimoni04@gmail.com",
    Password: "0E85CBA4F3D181D6EF4CDB87611342DF2481",
    To: 'klevissimoni04@gmail.com',
    From: "klevissimoni04@gmail.com",
    Subject: subject.value,
    Body: bodyMessage
  }).then(
    response => {
      if (response === "OK") {
        Swal.fire({
          title: "Success!!",
          text: "Message sent successfully!",
          icon: "success"
        });
      } else {
        Swal.fire({
          title: "Error",
          text: "Failed to send message.",
          icon: "error"
        });
      }
    }
  );
}

function checkInputs() {
  const items = document.querySelectorAll(".item");

  items.forEach(item => {
    const input = item;
    if (input.value.trim() === "") {
      item.classList.add("error");
    } else {
      item.classList.remove("error");
    }
  });

  checkEmail();
}

function checkEmail() {
  const emailRegex = /^[a-z\d.-]+@[a-z\d-]+\.[a-z]{2,3}(\.[a-z]{2,3})?$/;
  const errorTxtEmail = document.querySelector(".error-txt.email");

  if (!email.value.match(emailRegex)) {
    email.classList.add("error");
    errorTxtEmail.innerText = "Enter a valid email address";
  } else {
    email.classList.remove("error");
    errorTxtEmail.innerText = "";
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  checkInputs();

  if (![fullName, email, phone, subject, message].some(input => input.classList.contains("error"))) {
    sendEmail();
    form.reset();
  }
});

// Add keyup event listeners for immediate validation feedback
const inputs = document.querySelectorAll('.item');
inputs.forEach(input => {
  input.addEventListener('keyup', () => {
    checkInputs();
  });
});

