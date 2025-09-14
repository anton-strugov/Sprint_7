NO_REQUIRED_FIELD_CASE_DATA = (
    (None, 'no_login_user_password', 'no_login_user_first_name', 400, 'Недостаточно данных для создания учетной записи'),
    ('no_password_user_login', None, 'no_password_user_first_name', 400, 'Недостаточно данных для создания учетной записи'),
    ('no_first_name_user_login', 'no_first_name_user_password', None, 400, 'Недостаточно данных для создания учетной записи'),
    (None, None, None, 400, 'Недостаточно данных для создания учетной записи'),
)
