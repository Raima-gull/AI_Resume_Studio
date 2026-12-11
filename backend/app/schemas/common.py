from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Any
class RegisterIn(BaseModel): name:str=Field(min_length=2,max_length=80); email:EmailStr; password:str=Field(min_length=8,max_length=128)
class LoginIn(BaseModel): email:EmailStr; password:str
class ResumeIn(BaseModel): title:str="Untitled Resume"; template:str="modern"; accent_color:str="#6846d9"; data:dict[str,Any]=Field(default_factory=dict)
class GenerateIn(BaseModel): action:str; content:str=""; context:dict[str,Any]=Field(default_factory=dict)
class CoverLetterIn(BaseModel): job_title:str; company_name:str; job_description:str=""; experience:str=""; resume_id:Optional[str]=None; content:str=""
