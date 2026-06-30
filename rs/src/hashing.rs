use bcrypt::{hash, verify};
use crate::constants::COST_FACTOR;

enum PasswordError {
    EmptyPassword,
    PasswordTooLong,
    PasswordTooShort,
    HashError(bcrypt::BcryptError),
    VerifyError(bcrypt::BcryptError),
}

fn password_hashing(password: &str) -> Result<String, PasswordError> {
    if password.is_empty() {
        return Err(PasswordError::EmptyPassword);
    }

    if password.len() < 8 {
        return Err(PasswordError::PasswordTooShort);
    }

    if password.len() > 72 {
        return Err(PasswordError::PasswordTooLong);
    }

    hash(password, COST_FACTOR)
        .map_err(PasswordError::HashError)
}

fn verify_password(user_password: &str,passcode: &str,) -> Result<bool, PasswordError> {
    verify(user_password, passcode)
        .map_err(PasswordError::VerifyError)
}

fn needs_rehash(passcode: &str) -> bool {
    if let Some(parts) = passcode.split('$').nth(2) {
        if let Ok(cost) = parts.parse::<u32>() {
            return cost != COST_FACTOR;
        }
    }
    true
}