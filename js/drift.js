'use strict';
// The joining game: seven pieces of the world make Pangaea, and then drift to where they are today. Drag a piece, or press it and then its shadow.
// The shapes are today's coastlines; they turn as rigid pieces on the globe, with the turns that tools/film/continents.py uses for the film.
window.Drift = (() => {
  /* shapes: written by tools/film/continents.py art */
  const MAP = {"moves":{"ALL":[null,90.0,0,-24.0,[[190,1],[40,0]]],"AF":["ALL",0,4.0,-36.0,[[190,1],[30,0]]],"NZ":["AU",90.0,0,-15.0,[[85,1],[55,0]]],"NA":["AF",66.95,-12.02,75.55,[[190,1],[0,0]]],"EU":["NA",88.0,27.7,-38.0,[[110,1],[0,0]]],"GR":["NA",70.5,-94.4,-17.8,[[90,1],[35,0]]],"SA":["AF",43.9,-30.6,57.0,[[135,1],[0,0]]],"AN":["AF",-7.78,-31.42,58.0,[[170,1],[0,0]]],"MD":["AF",-3.4,-81.7,19.7,[[165,1],[120,0]]],"IN":["AN",-4.44,16.74,-89.5,[[132,1],[85,0.72],[50,0.2],[0,0]]],"AU":["AN",1.0,37.7,-31.0,[[95,1],[48,0.82],[0,0]]]},"pieces":{"north":{"NA":["-77.9 7.2 -78.4 8.1 -77.8 8.1 -79.1 9 -80.5 8.2 -80 7.5 -80.7 7.2 -81.1 7.9 -83.6 8.5 -84.7 9.9 -85.7 10 -85.7 11.1 -87.5 13.4 -91.4 14 -94.4 16.3 -96.5 15.7 -100.8 17.2 -105.3 19.7 -105.8 22.6 -109.4 25.7 -109.3 26.5 -112.2 29 -113 31.2 -114.9 31.9 -114.6 30 -109.5 23.2 -110 22.9 -112.1 24.8 -112.4 26.2 -115 27.7 -114.1 27.7 -114 28.4 -115.7 29.8 -117.3 33.1 -120.6 34.6 -122.5 37.5 -121.5 38.1 -123 38 -123.7 38.9 -124.5 42.8 -124 46.2 -123.2 46.2 -124.1 46.3 -124.7 48.4 -122.8 48.1 -122.7 47.1 -122.5 48.8 -123.8 50.1 -124.8 50 -124.9 50.9 -126.1 50.5 -127.7 51.2 -126.7 51.7 -127.9 51.7 -127.4 52.4 -126.7 52.1 -127 52.8 -128.1 51.8 -128.5 53.9 -129.6 53.3 -130.3 53.7 -129.6 55.5 -130 55.1 -130 55.9 -130.5 54.7 -131 56.1 -132.1 55.6 -131.6 56.2 -135.4 59.4 -135.1 58.2 -137 59 -136.6 58.2 -139.4 60 -144.1 60 -147.8 61.2 -148.4 60 -151.7 59.2 -151.4 60.7 -149.1 60.9 -149.6 61.5 -153 60.3 -153.4 58.8 -156.6 57 -163.3 54.8 -157.5 57.5 -156.8 59.1 -159 58.4 -160.4 59.1 -162.1 58.6 -162 60.7 -163.7 59.8 -165.4 60.5 -163.4 60.8 -166.1 61.8 -164.4 63.2 -161.1 63.6 -160.9 64.8 -166.1 64.6 -168.1 65.7 -164.5 66.6 -161 66.2 -162.4 66.9 -160.2 66.4 -166.8 68.4 -156.5 71.4 -151.9 70.5 -135.3 68.7 -135.7 69.3 -129.7 70.2 -132.7 68.8 -128 70.6 -125.5 69.4 -124.6 70.2 -124.3 69.4 -122.1 69.8 -115.4 68.9 -114 68.4 -115.1 67.8 -110.1 68 -107.3 66.4 -108 67.8 -105.8 68.6 -108.7 68.3 -106.2 68.9 -102.3 67.7 -97.5 67.6 -98.7 68.4 -96 68.2 -95.8 66.6 -93.4 68.6 -96.6 70.2 -94.7 72 -91.6 70.2 -92.9 69.7 -90.4 69.5 -90.2 68.3 -89.3 69.3 -88.2 68.9 -87.4 67.2 -84.9 68.8 -85.5 69.8 -82.4 69.6 -81.5 67.1 -83.4 66.4 -85 67 -83.9 66.2 -86.7 66.5 -87.3 65.4 -91.4 66 -87 65.1 -90.2 63.6 -93.7 64.1 -90.7 63.1 -93.2 62.4 -95 59.1 -94.3 58.3 -93.2 58.7 -92.8 56.9 -88.9 56.9 -85.4 55.1 -82.4 55.1 -80.9 51.1 -78.9 51.2 -79.7 54.7 -76.6 56.2 -78.5 58.7 -77.3 59.6 -77.4 62.6 -73.7 62.5 -71.4 61.2 -69.5 61 -70.7 60 -69.3 59.3 -70.2 58.8 -68.4 58.7 -69 57.9 -66 58.4 -64.5 60.3 -60.6 55.1 -57.4 54.6 -60.3 53.3 -57.4 54.2 -55.7 52.2 -60.1 50.3 -66.5 50.2 -69.7 48.2 -71 48.5 -69.8 48.1 -70.7 47.1 -74.3 45.5 -74.7 45 -65.4 49.3 -64.3 48.4 -66.7 48 -64.7 47.7 -65.3 47.1 -64.5 46.2 -61 45.3 -64.3 44.6 -65.5 43.5 -66.1 44.5 -63.4 45.4 -64.9 45.4 -64.6 45.9 -68.8 44.6 -71 42.3 -69.9 41.7 -74 40.8 -74 41.2 -74.9 38.9 -75.5 39.8 -75 38.4 -75.9 37.2 -75.9 39.5 -76.6 39.3 -76.3 38.1 -77 38.9 -76.3 37.1 -77.3 37.3 -76 36.9 -75.5 35.8 -75.9 36.7 -75.8 36.1 -76.7 36.2 -75.8 35.8 -77 35.5 -76.4 34.8 -80.8 32.4 -81.5 30.9 -80.1 26.8 -80.5 25.2 -81.1 25.1 -82.4 27.1 -82.7 28.9 -83.7 29.9 -85.3 29.7 -86.3 30.5 -90.2 30.4 -89.4 30 -89.4 29 -91.9 29.8 -95 29.7 -97.8 27.5 -97.1 26 -97.9 22.6 -97.4 21.3 -97.8 22 -95.9 18.8 -94.5 18.2 -91.5 18.5 -90.4 21 -87 21.6 -88.9 15.9 -85 16 -83.4 15.2 -83.9 11.3 -83.1 10 -81.4 8.8 -78.5 9.4 -77.3 8.1","-69.5 83 -61.6 82.2 -71.4 79.8 -78.6 79.1 -74.5 78.8 -75.9 78 -82.1 77.3 -78.3 76.6 -89.4 76.5 -88 77.8 -84.7 77.4 -82.7 77.8 -85.3 77.6 -84.8 78.5 -87.6 78.2 -81.8 79 -86.5 80.3 -80.5 79.6 -83 80.3 -76.9 80.9 -76.9 81.4 -86.3 80.6 -83.3 81.1 -88 80.7 -84.9 81.3 -89.6 81 -87.6 81.5 -91.6 81.7 -84.9 82.4 -79.5 81.9 -80.2 82.9 -69.6 83","-114.5 72.6 -112.8 73 -111.7 72.3 -110 73 -107.8 71.6 -108.2 73.1 -106.5 73.2 -104.5 71.1 -101 70.1 -103.5 69.6 -101.9 69 -106.7 69.4 -113.1 68.5 -117.2 70.1 -111.6 70.3 -117.6 70.6 -115.3 71.5 -119 71.8 -114.6 73.4 -114.5 72.6"],"GR":["-30 83.6 -25.8 83.3 -32 83 -21.6 82.6 -29.9 82.1 -21.3 82.1 -23.1 80.8 -19.6 81.6 -11.4 81.5 -20.2 80 -21.7 77.7 -18.5 76.8 -22.6 76.7 -19.5 75.8 -22.2 75.1 -19.3 74.5 -22.3 74.3 -20.5 73.5 -25.5 73.9 -27.6 73.1 -22 72.9 -22.3 72.1 -24.6 73 -26.7 72.7 -24.8 72.9 -22 71.7 -21.5 70.5 -27.1 71.6 -25.7 71.2 -29.1 70.4 -22.3 70 -26.5 68.7 -32.3 68.4 -36.4 65.8 -38 65.6 -38.2 66.4 -38.2 65.7 -41.1 65.1 -40.6 63.7 -42.9 62.7 -42.1 61.9 -43.9 59.8 -45.9 61.2 -48.2 60.8 -51.5 63.6 -50.1 64.7 -51 65.2 -51.9 64.2 -52.5 65.3 -51.1 65.8 -52.6 65.5 -53.4 66 -51.2 66.9 -53.5 66.1 -52.4 66.9 -53.9 67.1 -50.6 67.5 -53.7 67.5 -51.5 68.1 -53.4 68.3 -50.9 68.7 -50.3 70 -54.5 70.7 -50.9 70.4 -51 71 -53 71.2 -51.8 71.7 -53.4 71.6 -53.7 72.4 -54 71.5 -55.6 71.6 -54.7 72.9 -58.5 75.7 -68.1 76.1 -71.1 77 -66.4 77.3 -72.8 78.2 -65.8 79.2 -67.1 80.4 -60.8 81.9 -56.6 81.4 -59.3 82 -54.5 82.4 -53.6 81.7 -50 82.5 -44.7 81.8 -45.6 82.7 -41.4 82.8 -46.2 83.1 -30.7 83.6","-86.6 71 -84.8 71 -85.5 73.1 -81.9 73.7 -80.9 71.9 -75.7 72.6 -75 71.2 -73.8 71.8 -71.2 71.3 -72.6 70.8 -70.7 71.1 -71.4 70.1 -69.9 70.8 -68.4 70.5 -70.1 70 -67.4 70 -69.3 69.5 -66.7 69.2 -69.3 68.9 -64.9 68 -63.7 66.8 -61.4 66.7 -63.6 64.9 -65.4 65.8 -64.4 66.3 -68.7 66.2 -64.4 63.7 -65.1 62.6 -68.9 63.7 -66.1 61.9 -71.3 63.1 -73.3 64.6 -78 64.5 -77.3 65.5 -75.5 64.8 -73.6 65.5 -74.4 66.2 -72.2 67.3 -74.7 69 -76.6 68.7 -75.6 69.2 -79.1 70.6 -80.9 69.7 -88.8 70.5 -89.5 71.1 -87.1 71 -89.8 71.5 -89.9 72.4 -86.4 73.9 -85 71.4 -86.5 71"]},"south":{"SA":["-77.6 8.8 -76.8 7.9 -75.4 10.6 -71.7 12.4 -71.1 12 -72 11.6 -71.6 9 -71.1 9.7 -71.5 11 -69.8 11.5 -70 12.2 -68.1 10.5 -65.1 10.1 -61.9 10.7 -62.9 10.5 -62.7 10.1 -60.8 9.4 -61.3 8.4 -60.2 8.6 -58.8 7.7 -58.7 6.4 -58 6.8 -57.2 5.5 -53.8 5.8 -51.2 4.1 -49.9 1.2 -52.7 -1.6 -50.9 -0.9 -50.4 -2 -49.3 -1.7 -49.6 -2.7 -47.4 -0.6 -44.7 -1.7 -44.7 -3.2 -43.4 -2.4 -40 -2.9 -37.2 -4.9 -35.5 -5.2 -34.8 -7 -35.3 -9.2 -38.2 -12.8 -38.9 -12.8 -39.2 -17.7 -41 -22 -42 -22.9 -44.6 -23.1 -48.7 -25.4 -48.8 -28.6 -52 -32.1 -50.6 -30.4 -51.3 -30 -54.2 -34.7 -57.8 -34.5 -58.2 -32.5 -58.5 -34.3 -56.7 -36.9 -58.2 -38.4 -62.3 -38.8 -62.4 -40.9 -65.1 -40.9 -65 -42.1 -63.6 -42.7 -65 -42.7 -64.3 -43 -65.6 -45 -67.6 -46 -65.8 -47.9 -67.9 -50 -69 -50 -69.5 -51.6 -68.4 -52.3 -70.8 -52.8 -71.3 -53.9 -72.4 -53.4 -71.2 -52.8 -73.1 -53.2 -71.5 -52.6 -74 -52.6 -74.3 -52.1 -72.5 -52.3 -75.1 -50.7 -73.8 -50.9 -74.6 -48 -73.4 -48.1 -74.7 -47.7 -74.3 -46.8 -75.7 -46.7 -74 -45.4 -73.8 -46.6 -72.7 -44.6 -73.3 -44.2 -72.3 -41.5 -73.6 -41.8 -74 -41.1 -73.2 -39.2 -73.7 -37.3 -71.5 -32.7 -71.5 -28.9 -70.1 -21.4 -70.4 -18.4 -75.9 -14.6 -78.8 -8.6 -81.2 -5.9 -81.3 -4.3 -79.7 -2.6 -79.8 -2.1 -80.3 -2.7 -80.9 -2.3 -80.9 -1.1 -80.1 0.8 -78.9 1.2 -77.1 3.9 -77.9 7.2 -77.3 8.1"]},"africa":{"AF":["48.5 29.9 47.7 29.4 50.8 24.8 51 26 51.5 25.9 51.3 24.3 54.1 24.2 56.4 26.4 56.6 24.5 59.8 22.2 57.9 20.2 57.8 19 55.1 17 52.6 16.5 52.2 15.7 48.7 14.1 44 12.6 43.2 13.3 42.3 17.4 39.3 21 38.5 23.7 34.6 28.1 35 29.6 34.2 27.8 32.4 29.6 35.8 23.9 35.7 22.9 36.9 22 37.5 18.8 38.6 18.1 39.8 15.1 43.1 12.8 43.4 12.1 42.5 11.5 44.9 10.4 51.3 11.8 51.4 10.4 48 4.5 42.6 -0.3 39.2 -4.7 38.8 -6.1 39.5 -7 39.7 -10 40.6 -10.7 40.8 -14.8 39.8 -16.4 34.6 -19.7 35.5 -24.1 32.8 -25.6 32.5 -28.2 30 -31.3 25.6 -34 22.6 -34 20 -34.8 18.5 -34.3 18.2 -31.7 15.3 -27.3 14.5 -22.4 11.7 -17.8 11.8 -15.8 13.8 -10.9 12.3 -6.1 13.1 -5.9 12.2 -5.8 8.7 -0.6 9.4 0.3 10 0.2 9.3 0.6 9.7 4.1 8.3 4.9 6.1 4.3 5.5 5.6 3.7 6.6 -2 4.8 -4.4 5.3 -7.5 4.4 -9.1 5.1 -12.5 7.4 -13.7 9.9 -15.4 11.2 -15.1 12 -16.8 12.5 -16.8 13.4 -15.4 13.5 -16.4 13.4 -17.5 14.8 -16 17.9 -16.9 21.9 -12.9 27.9 -10.2 29.4 -9.2 32.6 -6.9 34 -5.4 35.9 -4.6 35.2 -1.9 35.1 1.3 36.5 11.1 37.1 10.3 33.7 19.1 30.3 20.1 31 20.1 32.2 21.6 32.9 29.1 30.8 31.1 31.6 33.9 31.2 36 34.5 36.2 36.8 39.5 37.4 43 37 48.2 31"],"MD":["49.5 -12.4 50.5 -15.4 50.2 -16 49.7 -15.5 47.2 -24.8 45.2 -25.6 44 -25 43.3 -22.4 44.4 -19.9 44 -17.4 44.5 -16.2 46.4 -15.9 48 -14.7 47.9 -13.7 49.5 -12.3"]},"eurasia":{"EU":["66.5 25.4 61.4 25.1 57.3 25.8 56.7 27.1 53.7 26.7 51.3 28.1 50.1 30.2 49 30.5 48.5 29.9 43 37 39.5 37.4 32.8 36 31.2 36.8 29.7 36.2 27.5 36.7 28.2 37 27.3 37 27.2 38 26.3 38.3 27.1 38.5 26.9 39.5 26.1 39.5 26.7 40.4 29 40.4 29.8 40.8 29.1 41.2 31.3 41.1 33.4 42 38.4 40.9 41.4 41.4 41.4 42.7 36.6 45.2 39.2 47.3 35.2 46.4 35 45.7 36.4 45.1 33.9 44.4 32.5 45.4 33.6 46.1 31.8 46.3 32.6 46.6 31.8 47.2 27.5 42.5 29 41 26.2 40.1 26.8 40.6 25.1 41 23.8 40.7 23.9 40 22.6 40.5 23.3 39.2 22.6 38.9 24 38.1 22.7 37.5 23.2 36.4 21.9 36.7 21.1 37.9 23.1 38.2 21.1 38.4 19.3 40.4 19.6 41.8 16 43.5 14.6 45.3 13.9 44.8 13.6 45.8 12.3 45.4 12.4 44.2 14.5 42.2 18.5 40.2 16.9 40.5 17.2 39 16.1 37.9 15.7 40 11.1 42.4 10.2 43.9 8.8 44.4 6.1 43.1 3.3 43.2 3.2 41.9 0.7 40.8 -0.3 39.5 0.2 38.8 -2.1 36.8 -5.6 36 -6.9 37.3 -9 37 -9.2 43.2 -7.7 43.8 -1.5 43.6 -1.1 45.5 -0.5 45 -1.1 46.3 -4.7 48.5 -1.4 48.7 -1.9 49.7 0.4 49.4 1.8 50.9 4.2 51.4 3.4 51.5 4.3 51.5 5.5 53.3 9.8 53.6 8.1 55.6 8.6 57.1 10.6 57.7 10.9 56.4 9.5 55 10.9 54 12.6 54.5 14.6 53.6 13.8 54.1 18.1 54.8 19.4 54.4 21.1 55.6 21.2 54.9 21.7 57.6 24.4 57.3 23.5 59.2 30.2 59.9 28.5 60.7 23 59.8 21.4 60.6 21.1 62.7 25.3 64.9 24.6 65.9 22.4 65.9 20.8 63.9 17.4 62.5 17.3 60.7 19 59.8 16.2 58.6 16.3 56.7 14.2 55.4 12.9 55.4 10.6 59.8 7.5 58 5.6 58.6 6.4 59.6 5.1 59.2 7 60.5 5.1 59.6 5 61 7.6 61.2 5.1 61.2 4.9 61.9 6.7 61.9 5.1 62.2 11.4 63.8 9.6 63.7 12.9 65.3 18.3 69.5 23.4 70 24.8 71 25 70.1 27.6 71.1 28.2 70.2 28.8 70.9 30.9 70.4 28.8 70.1 29.7 69.7 32 70 33.1 69.1 35.9 69.2 41 67.7 41.2 66.8 38.7 66.1 31.9 67.2 34.7 66 35 64.4 37.4 63.8 36.9 65.2 39.8 64.6 42.2 66.5 44.1 66 43.3 68.7 45.9 68.5 46.7 67.8 44.9 67.4 46.5 66.8 53.8 69 53.3 68.3 59.1 69 59.7 68.4 60.9 69.8 68.4 68.3 66.6 71.1 69.6 73 72.8 72.7 73.6 68.5 71.5 66.7 69 66.8 72.1 66.3 75.1 68.9 78.9 67.6 77.7 68.9 73.8 69.2 74.8 72.8 75.3 71.3 78.3 70.9 76 71.9 78.2 72.4 83.1 71.7 83.1 70.1 83.5 71.7 80.6 73.6 86.9 73.9 86.7 73.1 87 75.2 93.3 76.1 99.5 75.8 98.8 76.5 101.6 76.4 104 77.7 106.4 76.5 111.4 76.7 113.7 75.5 105.1 72.8 110.3 74 113 73.9 113.7 72.6 115.3 73.7 122.3 72.9 123.5 73.7 127.7 73.5 131 70.7 132.7 71.9 137.9 71.1 140 71.5 140.8 72.9 146.8 72.3 145.2 71.7 149.5 72.2 152.5 70.8 159.4 70.8 160.9 68.5 163.2 69.7 167.9 69.7 169.6 68.8 170.5 70.1 179.3 69.3 180 65.1 174.5 64.7 178.2 64.4 179.1 62.3 177 62.8 170.4 60 169.2 60.6 166.3 59.9 166.4 60.5 163.7 60 162 58.1 163.2 57.8 163.3 56.2 162.1 56.1 162.1 54.8 160.1 54.2 160 53.1 158.5 53 156.7 51 156 56.7 163.7 60.9 165.4 62.5 163.3 62.6 163.1 61.6 160.2 60.6 160.3 61.9 157.1 61.7 154.3 59.8 155.2 59.2 151.3 58.9 152.3 59.2 149.6 59.8 148.7 59.3 142.6 59.2 135.3 54.9 136.8 54.6 136.7 53.8 137.7 54.3 137.3 53.5 139.7 54.3 141.4 53.3 140.2 48.5 135.1 43.5 133.2 42.7 131.8 43.3 129.7 40.9 127.6 39.8 129.4 37.1 129.2 35.2 126.5 34.3 126.6 37.8 124.7 38.1 125.6 38.7 124.3 40 121.2 38.7 121.8 41 117.8 39.1 117.7 38.4 119.3 37.1 120.8 37.8 122.7 37.4 119.2 34.8 121.9 31.8 120 31.9 121.9 30.9 120.2 30.2 122.1 29.9 121.6 28.3 119.1 26.1 119.6 25.4 116.5 22.9 114.3 22.3 113.5 23.1 113.5 22.2 110.4 21.3 110.3 20.3 109.9 21.5 108.6 21.9 106.7 21 105.6 19 108.8 15.4 109.4 12.6 109 11.3 106.6 10.5 106.6 9.9 106.1 10.2 106.5 9.6 105.8 10 106.2 9.4 104.8 8.6 105 10.1 103.2 10.9 102.6 12.2 100.9 12.7 101 13.4 100 13.4 99.3 9.3 99.8 9.3 100.4 7.2 103.2 5.3 104.3 1.4 101.3 2.9 100.1 6.4 98.3 8.2 98.9 11.7 97.7 16.6 96.9 17.4 95.4 15.7 94.7 16.5 94.2 16 94.6 17.6 93.5 19.4 94 19.4 92.4 20.7 95.2 26 95.3 27.8 88 27.7 84 28.7 80 30.4 74.2 34.6 71.8 34.4 66.8 25.6","116.8 6.7 119.3 5.4 117.1 3.6 119 1 117.9 1.1 116 -3.6 114.7 -4.2 114.3 -3.2 113 -2.9 111.9 -3.6 111.7 -2.9 110.3 -3 109.1 1.5 109.6 2 111.2 1.4 111.5 2.7 115.4 5 116.8 6.8","96.5 5.2 97.5 5.2 103 0.6 102.5 0.2 103.7 0.3 103.4 -0.6 104.4 -1 104.7 -2.6 105.4 -2.4 106 -3.1 105.7 -5.8 104.6 -5.9 101.6 -3.2 98.6 1.9 95.2 5.6 96.3 5.3","-3.1 58.5 -4.1 57.6 -1.8 57.5 -3.8 56.1 -1.7 55.6 0 52.9 1.7 52.8 0.4 51.5 1.4 51.2 -5.6 50.1 -2.4 51.7 -5.2 51.7 -4.3 53.1 -2.7 53.3 -2.8 54.1 -3 55 -5 54.8 -4.6 55.9 -5.7 55.3 -5.2 56.8 -6.1 56.7 -5 58.6 -3.1 58.6","141.2 41.4 142 39.4 140.4 35.2 139.8 34.9 139.8 35.7 138.8 34.6 138.7 35.1 138.2 34.6 136.8 35.1 135.7 33.5 134.7 34.8 130.9 34 132.9 35.5 135.9 35.6 136.8 37.4 137.2 36.8 138.3 37.2 141.1 41.5","124.9 1 123.8 0.3 120.2 0.3 120.7 -1.4 123.4 -0.8 121.4 -1.9 122.9 -4.4 121.6 -4.8 120.7 -2.7 120.4 -5.6 119.6 -5.6 119.6 -4 118.8 -2.7 120.3 1 123.9 0.9 125.1 1.7 125 1.1","107.4 -6 108.7 -6.8 112.5 -6.9 113 -7.7 114.4 -7.8 114.6 -8.8 105.3 -6.8 106.1 -5.9 107.3 -6"]},"india":{"IN":["92.4 20.7 90.6 23.6 90.2 21.8 90 22.5 89.6 21.8 89.5 22.3 88.1 21.6 87.9 22.4 86.3 19.9 85.2 19.8 82.3 16.6 80.3 15.7 79.8 10.3 78.9 9.6 79.4 9.2 77.5 8.1 76.6 8.9 73.5 16.1 72.7 19.8 73.1 21.8 72.2 22.3 72 21.2 70.5 20.8 69 22.3 70.5 23.1 68.8 23.1 68.8 23.9 67.6 23.9 66.5 25.4 71.8 34.4 74.2 34.6 80 30.4 84 28.7 88 27.7 95.3 27.8 95.2 26 92.8 21"]},"antarctica":{"AN":["-57 -63.4 -61.7 -65 -61 -66.3 -63.8 -66.3 -65.5 -67.4 -61.5 -70.5 -60.7 -74.3 -70.6 -76.7 -77.2 -76.6 -73.3 -77.9 -80.6 -77.8 -77.5 -78.7 -83.8 -78 -83.7 -78.5 -80.9 -79.5 -76.2 -79.4 -79.7 -80 -75.1 -80.9 -70.7 -80.6 -62.5 -81.6 -66.1 -82 -60.5 -82.2 -59.5 -83.5 -54 -82.2 -48.4 -81.9 -45 -82.4 -38.8 -80.9 -23.4 -79.9 -36.2 -78.8 -34.1 -77.4 -26.1 -76 -18.3 -75.4 -14.6 -73.9 -16.4 -73.4 -11.5 -72.4 -12.4 -71.4 -10.3 -70.9 -8.5 -71.7 -5.9 -70.7 -6.1 -71.3 -0.5 -71.7 2.6 -70.9 9.1 -70.2 11.7 -70.8 13.1 -70.1 19 -70.2 19.7 -70.9 21.7 -70.3 26.5 -71 32.6 -70 33.5 -68.7 38.9 -70.2 40.2 -68.8 46.6 -67.3 48.4 -68 48.5 -67 50.6 -67.2 51.9 -66 55.5 -66 57.2 -66.6 56.2 -67.3 69.6 -67.8 69.1 -69.9 67.3 -70.3 69.3 -70.4 67.3 -73.3 73.3 -69.8 84.5 -67.1 102.7 -65.9 109.5 -66.9 113.1 -65.8 115.6 -66.8 114 -67.4 125.9 -66.4 128.4 -67.1 130.6 -66.2 135.4 -66.1 143.7 -66.9 144 -67.9 146 -67.6 151.3 -68.8 153.9 -68.3 159.8 -69.5 162.2 -71 162.7 -70.3 170.4 -71.4 169.5 -73.1 166.5 -72.9 165.7 -73.9 164.8 -73.4 165.4 -74.6 163.4 -74.4 160.9 -75.3 167.1 -78.6 161.7 -78.5 158.6 -80.3 161.3 -82.5 -156.8 -85.2 -174.2 -82.8 -159.4 -83.5 -153 -82.4 -156.5 -81.2 -148 -80.8 -148.2 -79.8 -156.1 -78.7 -154.3 -78.3 -158.3 -78 -158.2 -77.2 -145.7 -77.5 -148.5 -76.1 -145.4 -76.4 -146 -75.9 -135.4 -74.7 -115.2 -74.5 -114.6 -73.9 -114.1 -75 -111.2 -74.2 -111.4 -75.2 -98.8 -75.3 -102.9 -73.8 -98.9 -73.6 -102.9 -72.7 -90.9 -73.3 -88.8 -72.7 -82.2 -73.9 -80.4 -72.9 -77 -73.8 -68 -72.9 -67.5 -67.1 -63.8 -65 -57.1 -63.3"]},"australia":{"AU":["143.2 -12 143.8 -14.3 145.3 -14.9 146.4 -19 148.8 -20.3 149.7 -22.4 150.7 -22.4 153.2 -26 153.6 -28.7 152.9 -31.4 151.3 -33.6 149.9 -37.5 147.9 -37.9 146.4 -39.1 144.9 -37.9 143.5 -38.8 141.4 -38.4 139.8 -37.2 139.3 -35.4 138.2 -35.6 138.1 -34.2 136.9 -35.2 137.8 -32.6 135.6 -34.9 134.2 -32.5 131.1 -31.5 125.9 -32.3 123.5 -33.9 119.9 -34 117.6 -35.1 115 -34.3 115.7 -31.7 113.2 -26.2 113.8 -26.5 113.5 -25.6 114.2 -26.3 113.4 -24.4 114 -21.9 114.1 -22.5 116.7 -20.7 121 -19.6 122.3 -18.1 122.3 -17.1 123 -16.4 123.6 -17.5 123.6 -16.2 124.8 -16.4 124.4 -15.5 126.1 -14 127.5 -14 128.1 -15.3 128.6 -14.8 129.6 -15.1 129.4 -14.4 130.6 -12.4 132.7 -12.1 132 -11.2 136.9 -12.2 135.5 -14.9 140 -17.7 141.3 -16.5 142.5 -10.7 143.1 -11.9","133.5 -0.7 134.1 -0.8 134.2 -2.3 135.1 -3.3 137.9 -1.5 144.5 -3.8 145.7 -5.4 147.8 -6.3 147 -6.9 148.6 -9.1 150.8 -10.2 147.8 -10.1 146 -8.1 144.5 -7.6 142.2 -8.2 143.4 -8.8 142.6 -9.3 141.1 -9.2 140.1 -7.9 138.9 -8.3 139.2 -7.2 138.3 -5.7 134 -3.8 133.8 -3.1 133 -4.1 132 -2.8 133.9 -2.1 132.3 -2.2 131 -1.4 132.4 -0.4 133.3 -0.6"],"NZ":["173.1 -41.3 174.3 -41 174.3 -41.7 172.6 -43.3 173.1 -43.9 171.2 -44.3 170.8 -45.9 169.3 -46.6 166.7 -46.2 167.2 -45 171 -42.9 172.6 -40.5 173.1 -41.2","173.3 -34.9 174.3 -35.2 174.7 -36.8 175.5 -37.2 175.5 -36.5 176.1 -37.6 178.5 -37.7 175.3 -41.6 174.6 -41.3 175.2 -40.1 173.8 -39.3 174.9 -37.1 172.7 -34.5 173.2 -34.9"]}},"hue":{"north":"#f09a4a","south":"#7cbf5a","africa":"#f3c74a","eurasia":"#c58fd0","india":"#e8655f","antarctica":"#f4f9fc","australia":"#3fb39d"},"edge":{"north":"#b96a22","south":"#4f8f35","africa":"#b98a1c","eurasia":"#8a5a98","india":"#a83a36","antarctica":"#8fb0c4","australia":"#237f70"}};
  // The board's own units: the map is W x SEA, and the sand with the free pieces is below it.
  const W = 1000, SEA = 870, H = 1290, LON0 = 11, PAST = 220, NAMES = Object.keys(MAP.pieces);
  const TRAY = ['australia', 'africa', 'india', 'north', 'antarctica', 'eurasia', 'south'];
  const THEN = { x: 16, y: -1, k: 4.5 }, NOW = { x: 0, y: 0, k: W / 362 }; // middle of the view in map degrees, and board units per degree
  const RAD = Math.PI / 180, mix = (a, b, t) => a + (b - a) * t, clamp = (x, a, b) => Math.max(a, Math.min(b, x));

  // ---- the globe
  const unit = (lon, lat) => [Math.cos(lat * RAD) * Math.cos(lon * RAD), Math.cos(lat * RAD) * Math.sin(lon * RAD), Math.sin(lat * RAD)];
  const times = (a, b) => a.map(r => [0, 1, 2].map(j => r[0] * b[0][j] + r[1] * b[1][j] + r[2] * b[2][j]));
  function turn(lat, lon, deg) {
    const [x, y, z] = unit(lon, lat), c = Math.cos(deg * RAD), s = Math.sin(deg * RAD), v = 1 - c;
    return [[c + x * x * v, x * y * v - z * s, x * z * v + y * s], [y * x * v + z * s, c + y * y * v, y * z * v - x * s], [z * x * v - y * s, z * y * v + x * s, c + z * z * v]];
  }
  // How closed an ocean is at an age, between the listed ages.
  function closed(steps, age) {
    const s = steps.slice().sort((a, b) => a[0] - b[0]);
    if (age <= s[0][0]) return s[0][1];
    for (let i = 1; i < s.length; i++) if (age <= s[i][0]) return mix(s[i - 1][1], s[i][1], (age - s[i - 1][0]) / (s[i][0] - s[i - 1][0]));
    return s[s.length - 1][1];
  }
  function pose(block, age) {
    const [parent, lat, lon, deg, steps] = MAP.moves[block], m = turn(lat, lon, deg * closed(steps, age));
    return parent ? times(pose(parent, age), m) : m;
  }
  // The Robinson projection: the width of every fifth parallel, and its distance from the equator.
  const RX = [1, .9986, .9954, .99, .9822, .973, .96, .9427, .9216, .8962, .8679, .835, .7986, .7597, .7186, .6732, .6213, .5722, .5322], RY = [0, .062, .124, .186, .248, .31, .372, .434, .4958, .5571, .6176, .6769, .7346, .7903, .8435, .8936, .9394, .9761, 1], TALL = 1.3523 / .8487 / RAD;
  function flat(lon, lat) {
    const a = Math.min(89.999, Math.abs(lat)) / 5, i = Math.floor(a), f = a - i;
    return [lon * mix(RX[i], RX[i + 1], f), Math.sign(lat) * mix(RY[i], RY[i + 1], f) * TALL];
  }
  const VEC = {};
  for (const p of NAMES) VEC[p] = Object.entries(MAP.pieces[p]).map(([b, rings]) => [b, rings.map(r => { const n = r.split(' ').map(Number), v = []; for (let i = 0; i < n.length; i += 2) v.push(unit(n[i], n[i + 1])); return v; })]);
  // The outlines of a piece at an age, in map degrees from the middle of the map: a list of rings of [x, y].
  function rings(piece, age) {
    const out = [];
    for (const [block, list] of VEC[piece]) {
      const m = pose(block, age);
      for (const ring of list) {
        let last = null, sum = 0;
        const q = ring.map(([x, y, z]) => {
          let lon = Math.atan2(m[1][0] * x + m[1][1] * y + m[1][2] * z, m[0][0] * x + m[0][1] * y + m[0][2] * z) / RAD - LON0;
          if (last !== null) lon -= 360 * Math.round((lon - last) / 360);
          last = lon; sum += lon;
          return [lon, Math.asin(clamp(m[2][0] * x + m[2][1] * y + m[2][2] * z, -1, 1)) / RAD];
        });
        const gap = last - q[0][0], round = Math.abs(gap) > 180 ? Math.sign(gap) : 0, shift = -360 * Math.round(sum / q.length / 360);
        // A ring that goes all the way around holds the pole: it is closed along the bottom of the map.
        if (round) q.push([q[0][0] + 360 * round, q[0][1]], [q[0][0] + 360 * round, -90], [q[0][0], -90]);
        for (const s of round ? [-360, 0, 360] : [0]) out.push(q.map(([lon, lat]) => flat(lon + shift + s, lat)));
      }
    }
    return out;
  }
  const onBoard = (list, v) => list.map(r => r.map(([x, y]) => [(x - v.x) * v.k + W / 2, (v.y - y) * v.k + SEA / 2]));
  const line = list => list.map(r => 'M' + r.map(([x, y]) => x.toFixed(1) + ' ' + y.toFixed(1)).join('L') + 'Z').join('');
  function globeEdge(v) {
    const e = []; for (let l = -90; l <= 90; l += 5) e.push(flat(180, l));
    return line(onBoard([e.concat(e.slice().reverse().map(([x, y]) => [-x, y]))], v));
  }
  function box(list) {
    let a = 1e9, b = 1e9, c = -1e9, d = -1e9;
    for (const r of list) for (const [x, y] of r) { a = Math.min(a, x); b = Math.min(b, y); c = Math.max(c, x); d = Math.max(d, y); }
    return { x: a, y: b, w: c - a, h: d - b };
  }
  function inside(list, x, y) {
    let hit = false;
    for (const r of list) for (let i = 0, j = r.length - 1; i < r.length; j = i++) if ((r[i][1] > y) !== (r[j][1] > y) && x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) hit = !hit;
    return hit;
  }
  // Where each piece belongs in Pangaea: its outline, the room around it (never smaller than a finger) and the middle of its mainland.
  const LEAST = 180;
  const homes = NAMES.map(p => {
    const list = onBoard(rings(p, PAST), THEN), b = box(list), m = box([list.reduce((a, r) => box([r]).w * box([r]).h > box([a]).w * box([a]).h ? r : a)]), w = Math.max(b.w + 12, LEAST), h = Math.max(b.h + 12, LEAST);
    return { name: p, list, d: line(list), x: b.x - (w - b.w) / 2, y: b.y - (h - b.h) / 2, w, h, cx: m.x + m.w / 2, cy: m.y + m.h / 2 };
  });
  // The free pieces lie on the sand, four and three; each cell is far wider than a finger.
  function tray(i) {
    const k = TRAY.indexOf(NAMES[i]), top = k < 4, w = 236;
    return { x: top ? 14 + k * 245 : 136 + (k - 4) * 245, y: top ? SEA + 14 : SEA + 216, w, h: 190 };
  }

  function mount(root, cfg, { onLay, onHint, onDone }) {
    const n = NAMES.length, still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    const at = r => `left:${r.x / W * 100}%;top:${r.y / H * 100}%;width:${r.w / W * 100}%;height:${r.h / H * 100}%`;
    const hue = p => `fill="${MAP.hue[p]}" stroke="${MAP.edge[p]}"`;
    root.innerHTML = `<div class="drift-board" role="group" aria-label="לוח חיבור היבשות" style="--ratio:${W / H}"><svg class="drift-map" viewBox="0 0 ${W} ${SEA}" aria-hidden="true"><clipPath id="drift-world"><path class="drift-edge" d="${globeEdge(THEN)}"/></clipPath><path class="drift-sea drift-edge" d="${globeEdge(THEN)}"/>${homes.map((q, i) => `<path class="drift-shade" data-shade="${i}" d="${q.d}"/>`).join('')}<g clip-path="url(#drift-world)">${homes.map((q, i) => `<path class="drift-land" data-land="${i}" ${hue(q.name)} d="${q.d}"/>`).join('')}</g><text class="drift-note" x="${W - 16}" y="${SEA - 18}" direction="rtl">מַפָּה לְהַמְחָשָׁה</text></svg><img class="drift-globe" src="${cfg.globe}" alt="">${homes.map((q, i) => `<button class="drift-place" data-place="${i}" aria-label="צללית ${i + 1} מתוך ${n}" style="${at({ x: q.cx - LEAST / 2, y: q.cy - LEAST / 2, w: LEAST, h: LEAST })}"></button>`).join('')}${homes.map((q, i) => `<button class="drift-piece" data-piece="${i}" aria-label="${cfg.pieces[q.name].label}" aria-pressed="false" style="${at(tray(i))}"><svg viewBox="${q.x} ${q.y} ${q.w} ${q.h}" aria-hidden="true"><path ${hue(q.name)} d="${q.d}"/></svg></button>`).join('')}</div>`;
    const board = root.firstElementChild, all = s => [...root.querySelectorAll(s)], edges = all('.drift-edge'), caption = root.querySelector('.drift-note'), shades = all('.drift-shade'), lands = all('.drift-land'), places = all('.drift-place'), pieces = all('.drift-piece');
    const laid = Array(n).fill(false);
    let picked = null, held = null, count = 0;
    const put = (i, r) => { pieces[i].style.cssText = at(r); };
    function pick(i) {
      picked = i;
      pieces.forEach((el, k) => { el.classList.toggle('picked', k === i); el.setAttribute('aria-pressed', String(k === i)); });
      board.classList.toggle('choosing', i !== null);
    }
    function flash(els, name) {
      els.forEach(el => { el.classList.remove(name); void el.getBoundingClientRect(); el.classList.add(name); });
      setTimeout(() => els.forEach(el => el.classList.remove(name)), 1500);
    }
    // Which free shadow a point means: the one it is on, or the one whose middle is close. The piece's own shadow comes first.
    function meant(x, y, own, reach) {
      const far = i => Math.hypot(homes[i].cx - x, homes[i].cy - y);
      if (!laid[own] && (inside(homes[own].list, x, y) || far(own) < reach)) return own;
      const free = homes.map((_, i) => i).filter(i => !laid[i] && (inside(homes[i].list, x, y) || far(i) < 60));
      return free.length ? free.sort((a, b) => far(a) - far(b))[0] : -1;
    }
    // Lays piece i, if this is its shadow; otherwise it goes back to the sand and its own shadow blinks.
    function lay(i, place) {
      if (place !== i) { put(i, tray(i)); pick(null); flash([shades[i]], 'here'); onHint(); return false; }
      laid[i] = true; count++; pick(null);
      pieces[i].disabled = places[i].disabled = true; pieces[i].classList.add('laid');
      lands[i].classList.add('on'); shades[i].classList.add('full');
      onLay(NAMES[i], count, n);
      if (count === n) { board.classList.add('whole'); later(cfg.wait ?? 1900, () => { onDone(); later(still ? 0 : cfg.pause ?? 2600, sail); }); }
      return true;
    }
    // A restart or another page replaces the board; whatever was still to come is then dropped.
    const later = (ms, fn) => setTimeout(() => { if (board.isConnected) fn(); }, ms);
    function show(age, t) {
      const v = { x: mix(THEN.x, NOW.x, t), y: mix(THEN.y, NOW.y, t), k: mix(THEN.k, NOW.k, t) };
      const edge = globeEdge(v); edges.forEach(el => el.setAttribute('d', edge));
      lands.forEach((el, i) => el.setAttribute('d', line(onBoard(rings(NAMES[i], age), v))));
    }
    // Pangaea breaks, and every piece goes to its place of today.
    function sail() {
      board.classList.add('sailing');
      const end = () => { show(0, 1); caption.textContent = 'הַמַּפָּה שֶׁל הַיּוֹם'; board.classList.add('done'); };
      if (still) return end();
      const long = cfg.sail ?? 9000; let start = null;
      const step = now => {
        if (!board.isConnected) return;
        start = start ?? now;
        const t = clamp((now - start) / long, 0, 1), soft = t * t * (3 - 2 * t);
        if (t >= 1) return end();
        show(PAST * (1 - clamp(t * 1.02, 0, 1)) ** 1.15, clamp(soft * 1.25, 0, 1)); requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }
    board.addEventListener('pointerdown', e => {
      const el = e.target.closest('.drift-piece');
      if (!el || el.disabled || held || (e.pointerType === 'mouse' && e.button)) return;
      const b = board.getBoundingClientRect(), i = +el.dataset.piece, r = el.getBoundingClientRect(), k = W / b.width;
      // The piece grows to its real size around its middle, which may still be sliding back to the sand.
      held = { id: e.pointerId, i, el, x: e.clientX, y: e.clientY, mx: (r.left + r.width / 2 - b.left) * k, my: (r.top + r.height / 2 - b.top) * k, fx: (e.clientX - b.left) * k, fy: (e.clientY - b.top) * k, pos: null };
      try { el.setPointerCapture(e.pointerId); } catch (err) { /* pointer already gone */ }
    });
    board.addEventListener('pointermove', e => {
      if (!held || e.pointerId !== held.id) return;
      const k = W / board.getBoundingClientRect().width, dx = e.clientX - held.x, dy = e.clientY - held.y, q = homes[held.i];
      if (!held.pos && Math.hypot(dx, dy) < 8) return;
      if (!held.pos) { if (picked !== null) pick(null); held.el.classList.add('held'); }
      const cx = clamp(held.mx + dx * k, 40, W - 40), cy = clamp(held.my + dy * k, 40, H - 40);
      held.pos = { x: cx, y: cy, fx: held.fx + dx * k, fy: held.fy + dy * k };
      put(held.i, { x: cx - q.w / 2, y: cy - q.h / 2, w: q.w, h: q.h });
    });
    const release = drop => e => {
      if (!held || e.pointerId !== held.id) return;
      const { i, el, pos } = held, q = homes[i]; held = null; el.classList.remove('held');
      if (!pos) { if (drop) pick(picked === i ? null : i); return; } // a press without a drag
      // The middle of the dropped outline against the middle of the shadow's outline.
      const near = Math.hypot(pos.x - q.x - q.w / 2, pos.y - q.y - q.h / 2) < 125, place = !drop ? -1 : near ? i : pos.y > SEA ? -1 : meant(pos.x + q.cx - q.x - q.w / 2, pos.y + q.cy - q.y - q.h / 2, i, 125);
      if (place < 0) put(i, tray(i)); else lay(i, place);
    };
    board.addEventListener('pointerup', release(true));
    board.addEventListener('pointercancel', release(false));
    board.addEventListener('dragstart', e => e.preventDefault());
    board.addEventListener('click', e => {
      const el = e.target.closest('button'), keys = !e.detail; // keyboard and screen readers; presses on pieces were handled above
      if (el && el.dataset.piece) {
        if (!keys) return;
        const i = +el.dataset.piece; pick(picked === i ? null : i);
        if (picked !== null) places.find(p => !p.disabled).focus();
        return;
      }
      if (count === n) return;
      const b = board.getBoundingClientRect(), k = W / b.width, x = (e.clientX - b.left) * k, y = (e.clientY - b.top) * k;
      if (picked === null) { if (keys ? el : y < SEA && homes.some((q, i) => !laid[i] && inside(q.list, x, y))) flash(pieces.filter(p => !p.disabled), 'nudge'); return; }
      const i = picked, place = keys ? (el ? +el.dataset.place : -1) : y > SEA ? -1 : meant(x, y, i, 80);
      if (place < 0) return;
      const ok = lay(i, place);
      if (keys && count < n) (ok ? pieces.find(p => !p.disabled) : pieces[i]).focus();
    });
    board.addEventListener('keydown', e => { if (e.key === 'Escape' && picked !== null) { const i = picked; pick(null); pieces[i].focus(); } });
  }
  return { mount, homes, tray, rings, inside, names: NAMES, size: [W, SEA, H, LEAST] };
})();
