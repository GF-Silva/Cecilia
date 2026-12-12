from cecilia.core.exceptions import BaseError

class OpenRouterReasoningTypeError(BaseError):
    def __init__(
        self,
        title: str = 'Invalid reasoning type', 
        status_code: int = 500, 
        message: str = 'The reasoning type is invalid. Maybe try with another model?', 
        error_code: str = 'INVALID_REASONING_TYPE'
    ):
        self.title=title
        self.status_code=status_code
        self.message=message
        self.error_code=error_code

        super().__init__(
            title=title,
            status_code=status_code,
            message=message,
            error_code=error_code
        )

class UnsupportedFileTypeError(BaseError):
    def __init__(
        self,
        file_type: str,
        title: str = 'This file type is not supported',
        status_code: int = 415,
        error_code: str = 'UNSUPPORTED_FILE_TYPE'
    ):
        super().__init__(
            title=title, 
            status_code=status_code, 
            message=f'The file type {file_type} is not supported', 
            error_code=error_code,
        )
