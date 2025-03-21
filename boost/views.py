from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Resume, ExtractedSkills
from .serializers import ResumeSerializer, ExtractedSkillsSerializer
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

class ResumeTextView(APIView):
    def post(self, request, *args, **kwargs):
        text = request.data.get('text', '')
        if not text:
            return Response({'error': 'Text is required'}, status=status.HTTP_400_BAD_REQUEST)

        resume = Resume.objects.create(text=text)
        skills = self.extract_skills(text)
        extracted_skills = ExtractedSkills.objects.create(resume=resume, skills=", ".join(skills))

        return Response({
            'resume': ResumeSerializer(resume).data,
            'skills': ExtractedSkillsSerializer(extracted_skills).data
        }, status=status.HTTP_201_CREATED)


    def extract_skills(self, text):
        prompt_template = "Extract only the skills from the given resume text in comma-separated format from the given text: \n{text}"
        prompt = PromptTemplate(
            input_variables=["text"], template=prompt_template
        )
        llm = ChatOpenAI(model="gpt-4o-mini-2024-07-18")
        chain = prompt | llm
        found_skills=chain.invoke(text)
        return found_skills.content.split(', ')
