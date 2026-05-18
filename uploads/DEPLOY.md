# Deploy — eessvolcan.com (Servidor 2)

## 1. Clonar / copiar proyecto al servidor
```bash
scp -r eessvolcan/ volcan@192.168.x.x:/home/volcan/
```

## 2. Entorno virtual y dependencias
```bash
cd /home/volcan/eessvolcan
python3 -m venv venv
source venv/bin/activate
pip install django gunicorn
```

## 3. Variables de entorno
```bash
export DJANGO_SECRET_KEY="genera-una-clave-con: python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'"
export DEBUG=False
```

## 4. Preparar archivos estáticos y BD
```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

## 5. Instalar configuración Nginx
```bash
sudo cp nginx_eessvolcan.conf /etc/nginx/sites-available/eessvolcan
sudo ln -s /etc/nginx/sites-available/eessvolcan /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

## 6. SSL con Certbot
```bash
sudo certbot --nginx -d eessvolcan.com -d www.eessvolcan.com
```

## 7. Servicio systemd
```bash
sudo mkdir -p /var/log/gunicorn
sudo cp gunicorn.service /etc/systemd/system/eessvolcan.service
sudo systemctl daemon-reload
sudo systemctl enable eessvolcan
sudo systemctl start eessvolcan
```

## 8. Verificar
```bash
sudo systemctl status eessvolcan
sudo journalctl -u eessvolcan -f
```
