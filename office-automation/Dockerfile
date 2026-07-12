FROM python:3.12

FROM nginx:alpine
# کپی فونت‌ها
COPY fonts/ /usr/share/nginx/html/fonts/

# کپی فایل‌های وب‌سایتت
COPY . /usr/share/nginx/html/

# اگر nginx.conf سفارشی داری
# COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /code

COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY . .