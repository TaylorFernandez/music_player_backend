# Music Data
1. A song should be allowed to be a part of multiple albums (Single/main album)
2. A song should be allowed to have multiple artist (collaboration)
3. An album should be allowed to have multiple artists (collaboration Ex: Movie Sound Track)
4. An album should be allowed to be classified by type (Album, EP, Single, ETC)


# How we get this data
1. Song data will be pushed through the app as long as the MP3 has the proper meta data. 
2. Users of the app will be able to login through an online portal and manage either songs from their library or other songs within the DB
3. Users will be able to update song data from within the web portal. This data will be moderated and will have to be approved from some sort of staff user
4. App will request data from the server when a song is played, album is visited or an artist page is visited. This will allow the most up to date data to be shown on the app without one specific user needing to update data individually. 


# Development Stages
1. Create a functional flutter app that is able to playback songs, playlists and albums using the devices built in music database
2. Create a backend that is able to store metadata sent from the client; This includes implementing support for a backend within the app
3. Create endpoints for fetching data about songs, artists and albums. Integrate into front end
4. Create a web portal for viewing data about songs. This will include a portal specific set of endpoints that will eventually support modifications from end users and moderators
5. Update web portal to allow full CRUD support. Integrate review system to prevent modifications from being applied before review. 
6. Celebrate