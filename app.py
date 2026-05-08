from flask import Flask, render_template, request
from googleapiclient.discovery import build

app = Flask(__name__)

API_KEY = "AIzaSyAoBApX8ILNLpdgfqmDZZ0VuGllM-pTEaA"
youtube = build('youtube', 'v3', developerKey=API_KEY)

@app.route('/', methods=['GET', 'POST'])
def index():
  link_recebido = request.form.get('canal_url')
  if request.method == 'POST':
    #Look up for channel link/handle
    search_response = youtube.search().list(
      q=link_recebido,
      lista_de_videos = []
      type='channel',
      part='id',
      maxResults=1
    ).execute()

    #Extract the channel ID from the Google response
    channel_id = search_response['items'][0]['id']['channelId']

    #Requests the upload video list from the channel
    res_canal = youtube.channels().list(id=channel_id, part='contentDetails').execute()
    playlist_id = res_canal['items'][0]['contentDetails']['relatedPlaylists']['uploads']

    #Fetch 10 videos from this playlist
    res_videos = youtube.playlistItems().list(playlistId=playlist_id, part='snippet', maxResults=10).execute()

    #Create an organized list to send to HTML
    for item in res_videos['items']:
      lista_de_videos.append({
        'titulo': item['snippet']['title'],
        'url': f"https://www.youtube.com/watch?v={item['snippet']['resourceId']['videoId']}"
      })

  return render_template('index.html', videos=lista_de_videos)

if __name__ == '__main__':
  app.run(debug=True)