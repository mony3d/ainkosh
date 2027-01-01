key=$1; urn=$2
curl -sL -c cj_$key -b cj_$key "https://www.normattiva.it/uri-res/N2Ls?$urn" -o p_$key.html
q=$(grep -o 'caricaAKN?[^"]*' p_$key.html | head -1 | sed 's/&amp;/\&/g')
curl -sL -c cj_$key -b cj_$key "https://www.normattiva.it/do/atto/$q" -o akn_$key.xml
echo "$key $q $(wc -c < akn_$key.xml) $(grep -c '<article' akn_$key.xml)"
