(function () {
  'use strict';

  function setWhitespaceValidity(field) {
    if (field.matches('input[type="text"], textarea')) {
      field.setCustomValidity(field.value.trim() ? '' : 'Please enter a value that is not only spaces.');
    }
  }

  function debounce(callback, delay) {
    var timer;
    return function () {
      clearTimeout(timer);
      var args = arguments;
      timer = setTimeout(function () { callback.apply(null, args); }, delay);
    };
  }

  function setupTakenCheck(field, url, parameter) {
    if (!field || !url) return function () {};
    var checkNow = function () {
      field.setCustomValidity('');
      if (!field.value.trim()) return;
      fetch(url + '?' + encodeURIComponent(parameter) + '=' + encodeURIComponent(field.value.trim()))
        .then(function (response) {
          if (!response.ok) throw new Error('Availability check failed.');
          return response.json();
        })
        .then(function (data) {
          field.setCustomValidity(data.taken ? 'This value is already in use.' : '');
        })
        .catch(function () {
          field.setCustomValidity('Unable to verify this value. Please try again.');
        });
    };
    var check = debounce(checkNow, 350);
    field.addEventListener('input', check);
    field.addEventListener('change', check);
    return checkNow;
  }

  function setupSignup(form) {
    var usernameCheck = setupTakenCheck(
      form.querySelector('[name="username"]'),
      form.dataset.usernameUrl,
      'username'
    );
    var emailCheck = setupTakenCheck(
      form.querySelector('[name="email"]'),
      form.dataset.emailUrl,
      'email'
    );
    var password = form.querySelector('[name="password1"]');
    var confirm = form.querySelector('[name="password2"]');

    function checkPasswords() {
      confirm.setCustomValidity(
        confirm.value && confirm.value !== password.value
          ? 'Passwords do not match.'
          : ''
      );
    }

    password.addEventListener('input', checkPasswords);
    confirm.addEventListener('input', checkPasswords);
    confirm.addEventListener('change', checkPasswords);
    form.addEventListener('submit', function () {
      checkPasswords();
      usernameCheck();
      emailCheck();
    });
  }

  function setupRecipeForm(form) {
    var nameField = form.querySelector('[name="name"]');
    var nameCheck = setupTakenCheck(nameField, form.dataset.recipeNameUrl, 'name');
    var rows = document.getElementById('ingredient-rows');
    var addButton = document.getElementById('add-ingredient');
    var template = document.getElementById('ingredient-empty-template');
    var totalForms = form.querySelector('input[name$="-TOTAL_FORMS"]');

    function ingredientFields() {
      return Array.prototype.slice.call(rows.querySelectorAll('[name$="-name"]'));
    }

    function checkIngredientNames() {
      var counts = {};
      ingredientFields().forEach(function (field) {
        field.setCustomValidity('');
        var value = field.value.trim().toLowerCase();
        if (value) counts[value] = (counts[value] || 0) + 1;
      });
      ingredientFields().forEach(function (field) {
        var value = field.value.trim().toLowerCase();
        if (value && counts[value] > 1) {
          field.setCustomValidity('Each ingredient can only be listed once.');
        }
      });
    }

    function refreshRemoveButtons() {
      var visibleRows = Array.prototype.slice.call(rows.querySelectorAll('[data-ingredient-row]'))
        .filter(function (row) { return !row.hidden; });
      visibleRows.forEach(function (row) {
        row.querySelector('.remove-ingredient').disabled = visibleRows.length === 1;
      });
    }

    addButton.addEventListener('click', function () {
      var index = parseInt(totalForms.value, 10);
      var holder = document.createElement('div');
      holder.innerHTML = template.innerHTML.replace(/__prefix__/g, index);
      rows.appendChild(holder.firstElementChild);
      totalForms.value = String(index + 1);
      refreshRemoveButtons();
    });

    rows.addEventListener('click', function (event) {
      var button = event.target.closest('.remove-ingredient');
      if (!button) return;
      var row = button.closest('[data-ingredient-row]');
      var deleteInput = row.querySelector('input[name$="-DELETE"]');
      if (deleteInput) deleteInput.checked = true;
      row.hidden = true;
      refreshRemoveButtons();
    });

    form.addEventListener('input', function (event) {
      setWhitespaceValidity(event.target);
      if (event.target.matches('[name$="-name"]')) checkIngredientNames();
    });
    form.addEventListener('change', function (event) {
      setWhitespaceValidity(event.target);
      if (event.target.matches('[name$="-name"]')) checkIngredientNames();
    });
    form.addEventListener('submit', function () {
      Array.prototype.slice.call(form.querySelectorAll('input[type="text"], textarea'))
        .forEach(setWhitespaceValidity);
      checkIngredientNames();
      nameCheck();
    });
    refreshRemoveButtons();
  }

  document.addEventListener('DOMContentLoaded', function () {
    var signup = document.getElementById('signup-form');
    var recipeForm = document.getElementById('recipe-form');
    if (signup) setupSignup(signup);
    if (recipeForm) setupRecipeForm(recipeForm);

    Array.prototype.slice.call(document.querySelectorAll('input[type="text"], textarea'))
      .forEach(function (field) {
        field.addEventListener('input', function () { setWhitespaceValidity(field); });
        field.addEventListener('change', function () { setWhitespaceValidity(field); });
      });
  });
})();
