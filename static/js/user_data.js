$(document).ready(function () {
  const table = $('#userTable').DataTable({
    ajax: {
      url: '/api/users',
      dataSrc: ''
    },
    columns: [
      { data: 'id' },
      { data: 'name' },
      { data: 'email' },
      { data: 'status' }
    ]
  });

  $('#userForm').submit(function (e) {
    e.preventDefault();

    const formData = {
      name: $('input[name="name"]').val(),
      email: $('input[name="email"]').val(),
      status: $('input[name="status"]').val()
    };

    $.ajax({
      url: '/api/users',
      method: 'POST',
      contentType: 'application/json',
      data: JSON.stringify(formData),
      success: function () {
        $('#addUserModal').modal('hide');
        $('#userForm')[0].reset();
        table.ajax.reload(); // Refresh DataTable
      },
      error: function () {
        alert('Failed to add user. Please try again.');
      }
    });
  });
});
