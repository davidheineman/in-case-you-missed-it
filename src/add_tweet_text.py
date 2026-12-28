#!/usr/bin/env python3
"""Add matching public post texts and URLs to an existing paper CSV.

Install: python3 -m pip install beautifulsoup4
Usage: uv run --with beautifulsoup4 python src/add_tweet_text.py RAW_EXPORT.csv --output .cache/rosinality_2026.csv

The mirror needs to be accessible in your environment. If you have an X API
bearer token with full-archive search access, use --x-api instead.
"""
import argparse, csv, datetime as dt, json, os, re, time
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlencode, urljoin
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

USER = 'rosinality'
PAPER_ID = re.compile(r'(?:arxiv\.org/(?:abs|pdf|html)/|alphaxiv\.org/abs/)(\d{4}\.\d{4,5})(?:v\d+)?', re.I)
UTC = dt.timezone.utc

def fetch(url, token=None):
    headers = {'User-Agent': 'PaperReadingList/1.0'}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    with urlopen(Request(url, headers=headers), timeout=40) as r:
        return r.read()

def record(index, post, text, urls, stamp):
    ids = set(PAPER_ID.findall(' '.join([text, *urls])))
    for key in ids:
        index[key][post] = dict(post_id=post, posted_at=stamp,
            tweet_url=f'https://x.com/{USER}/status/{post}', tweet_text=text)

def parse_mirror_page(html, index, year):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, 'html.parser')
    dates = []
    for item in soup.select('.timeline-item'):
        if item.select_one('.retweet-header, .pinned, .pinned-header'):
            continue
        author=item.select_one('.tweet-header .username')
        stamp=item.select_one('.tweet-date a')
        content=item.select_one('.tweet-content')
        if not author or author.get_text(strip=True).lower() != '@'+USER:
            continue
        if not stamp or not content:
            continue
        match=re.search(r'/status/(\d+)', stamp.get('href',''))
        if not match:
            continue
        post=match.group(1)
        date=dt.datetime.fromtimestamp(((int(post)>>22)+1288834974657)/1000,UTC)
        dates.append(date)
        if date.year != year:
            continue
        # Keep rendered text, including line breaks; extract expanded paper
        # URLs separately so display-shortened links still match.
        for br in content.find_all('br'):
            br.replace_with('\n')
        text=content.get_text(separator='',strip=False).strip()
        urls=[a.get('href','') for a in content.select('a[href]')]
        record(index, post, text, urls, date.isoformat())
    nxt=[a['href'] for a in soup.select('.show-more a[href]')
         if 'cursor=' in a['href'] and 'load more' in a.get_text(' ',strip=True).lower()]
    return dates, nxt[-1] if nxt else None

def mirror(index,args):
    # Start from a fresh timeline and follow its cursors.
    url=args.base.rstrip('/')+'/'+USER
    seen=set()
    for _ in range(args.max_pages):
        if not url or url in seen:
            break
        seen.add(url)
        html=fetch(url)
        dates, nxt=parse_mirror_page(html,index,args.year)
        if not dates:
            raise RuntimeError('Mirror returned no recognizable posts; try a working compatible mirror.')
        print(f'Page {len(seen)}; {len(index)} unique linked papers',flush=True)
        if min(dates).year < args.year or not nxt:
            break
        url=urljoin(url,nxt)
        time.sleep(args.delay)

def x_api(index,args):
    token=os.environ.get('X_BEARER_TOKEN')
    if not token:
        raise RuntimeError('Set X_BEARER_TOKEN to a token with full-archive search access.')
    start=dt.datetime(args.year,1,1,tzinfo=UTC)
    end=min(dt.datetime(args.year+1,1,1,tzinfo=UTC),dt.datetime.now(UTC)-dt.timedelta(seconds=30))
    params={'query':f'from:{USER} has:links -is:retweet',
            'start_time':start.strftime('%Y-%m-%dT%H:%M:%SZ'),
            'end_time':end.strftime('%Y-%m-%dT%H:%M:%SZ'),
            'max_results':100,'post.fields':'created_at,entities,note_post'}
    for i in range(args.max_pages):
        data=json.loads(fetch('https://api.x.com/2/tweets/search/all?'+urlencode(params),token))
        for p in data.get('data',[]):
            note=p.get('note_post') or p.get('note_tweet') or {}
            text=note.get('text',p.get('text',''))
            entities=[p.get('entities') or {},note.get('entities') or {}]
            urls=[u.get('unwound_url') or u.get('expanded_url') or u.get('url','')
                for e in entities for u in e.get('urls',[])]
            record(index,p['id'],text,urls,p.get('created_at',''))
        print(f'Page {i+1}; {len(index)} unique linked papers',flush=True)
        next_token=data.get('meta',{}).get('next_token')
        if not next_token: break
        params['next_token']=next_token
        time.sleep(args.delay)

def merge(rows,index,output):
    fields=list(rows[0])+['tweet_text','tweet_url','tweet_count','all_tweets_json']
    matched=0
    with open(output,'w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            tweets=sorted(index.get(row['arxiv_id'],{}).values(),
                          key=lambda p:p['posted_at'],reverse=True)
            first=tweets[0] if tweets else {}
            matched+=bool(tweets)
            writer.writerow({**row,'tweet_text':first.get('tweet_text',''),
                'tweet_url':first.get('tweet_url',''),'tweet_count':len(tweets),
                'all_tweets_json':json.dumps(tweets,ensure_ascii=False)})
    return matched

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--base',default='https://www.teapaw.org')
    parser.add_argument('--year',type=int,default=2026)
    parser.add_argument('--delay',type=float,default=2)
    parser.add_argument('--max-pages',type=int,default=500)
    parser.add_argument('--x-api',action='store_true')
    args=parser.parse_args()
    with args.csv.open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    if not rows: parser.error('Input CSV is empty')
    output=args.output or args.csv.with_name(args.csv.stem+'_with_tweets.csv')
    if output.resolve()==args.csv.resolve():
        parser.error('Output must not overwrite the original file')
    index=defaultdict(dict)
    try:
        (x_api if args.x_api else mirror)(index,args)
    except (HTTPError,URLError,RuntimeError) as error:
        print(f'Collection interrupted: {error}')
        if not index:
            return 1
    n=merge(rows,index,output)
    print(f'{n}/{len(rows)} input papers matched; saved {output}')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
