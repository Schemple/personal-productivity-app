class AppException(Exception):
    """
    common base class for all exceptions used in this app
    """

class AuthenticatorError(AppException):
    pass

class UserNotFoundError(AppException):
    pass

class InvalidPasswordError(AppException):
    pass

class PasswordMismatchError(AppException):
    pass