
## 1) Требования
- Установлен Docker

## 2) Клонирование или распаковка
Скаченный архив — распакуйте. И перейдите в папку
```bash
cd rest-api-docker
```

## 3) Сборка образа
```bash
docker build -t flask-messages .
```

## 4) Запуск контейнера c volume (мапим локальную ./data в /data)

```bash
mkdir -p data
docker run -d -p 8080:8080 -v "$(pwd)/data:/data" --name messages-api flask-messages
```

## 5) Примеры запросов

**Получить все сообщения**
```bash
curl http://localhost:8080/messages
```

**Добавить сообщение**  
```bash
curl -X POST -H "Content-Type: application/json" \
     -d '{"text":"Hello from Docker!"}' \
     http://localhost:8080/messages
```

## 6) Проверка сохранения в volume
Файл появится на хосте:
- Linux/macOS: `./data/messages.json`

## 7) Тест вручную
1. `GET /messages` → должен вернуть `[]`
2. `POST /messages` с `{"text":"Hello"}` → `201` и объект с `id`
3. `GET /messages` → должен вернуть массив с одним элементом
4. Проверить `data/messages.json` на хосте (содержимое не пустое)
5. Перезапустить контейнер и убедиться, что сообщение сохранилось