from pydantic import BaseModel, ConfigDict, model_validator,field_validator
from typing import Any, Dict
import re

class PostCreate(BaseModel):
    slug: str
    title: str
    body: str

    model_config = ConfigDict(extra="forbid")

    @field_validator('title')
    @classmethod
    def validate_title(cls, v):
        if len(v) < 3:
            raise ValueError('Заголовок должен быть минимум 3 символа!')
        return v
    
    @field_validator('slug')
    @classmethod
    def validate_slug(cls, v):
        """Проверяем, что slug содержит только допустимые символы"""
        if not re.match(r'^[a-z0-9-]+$', v):
            raise ValueError('Slug может содержать только латинские буквы, цифры и дефисы')
        if len(v) < 3:
            raise ValueError('Slug должен быть минимум 3 символа')
        
        return v

    @model_validator(mode='before')
    @classmethod
    def check_extra_fields(cls, data: Dict[str, Any]) -> Dict[str, Any]:
        """Проверяем лишние поля ДО создания модели"""
        allowed_fields = {'slug', 'title', 'body'}
        
        extra_fields = set(data.keys()) - allowed_fields
        
        if extra_fields:
            fields_str = ', '.join(f"'{field}'" for field in extra_fields)
            raise ValueError(
                f"Обнаружены запрещенные поля: {fields_str}. "
                f"Разрешены только: title, body, slug (опционально)"
            )
        
        return data