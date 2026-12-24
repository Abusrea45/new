from django.core.exceptions import ValidationError


class PasswordStrengthValidator:
    def validate(self, password, user=None):
        missing = []
        if not any(character.isupper() for character in password):
            missing.append('an uppercase letter')
        if not any(character.islower() for character in password):
            missing.append('a lowercase letter')
        if not any(character.isdigit() for character in password):
            missing.append('a digit')
        if missing:
            raise ValidationError(
                'Password must include ' + ', '.join(missing) + '.',
                code='password_strength',
            )

    def get_help_text(self):
        return 'Your password must include an uppercase letter, a lowercase letter and a digit.'
