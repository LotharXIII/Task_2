CREATE_USER_MESSAGE_ERRORS = {
    '403_already_exist': 'User already exists',
    '403_required_field': 'Email, password and name are required fields'
}

LOGIN_USER_MESSAGE_ERRORS = {
    '401': 'email or password are incorrect'
}

UPDATE_USER_MESSAGE_ERRORS = {
    '401': 'You should be authorised',
    '403': 'User with such email already exists'
}

CREATE_ORDER_MESSAGE_ERRORS = {
    '400': 'Ingredient ids must be provided',
    '401': 'You should be authorised',
    '500': 'Internal Server Error'
}

GET_USER_ORDERS_MESSAGE_ERRORS = {
    '401': 'You should be authorised'
}