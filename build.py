from pathlib import Path
import json
import hashlib
from html import escape
out=Path(__file__).resolve().parent/'dist'
asset_version={name:hashlib.sha256((out/'assets'/name).read_bytes()).hexdigest()[:12] for name in ('style.css','site.js')}
ig='https://www.instagram.com/updosbylivx/'
bridal='https://form.jotform.com/liviaabuckley14/updosbylivx-bridal-enquiries'
def button(text,href,secondary=False): return f'<a class="button {"secondary" if secondary else ""}" href="{href}">{text}</a>'
photo_alts={
 1:'Dark textured updo with soft curls by Livia',
 2:'Soft twisted half-up hairstyle with blonde curls',
 3:'Brunette half-up hairstyle with loose waves',
 4:'Voluminous blonde updo with sculpted curls',
 5:'Romantic blonde updo with face-framing curls',
 6:'Textured curled bun styled for a special occasion',
 7:'Smooth brunette French twist with a loose face-framing curl',
 8:'Detailed textured updo with swept-back curls',
 9:'Updo with soft face-framing curls, shown from the front',
 10:'High brunette ponytail with soft cascading curls',
 11:'Blonde ponytail with a wrapped base and loose curls',
}
new_photos={12: ('style-12.webp', 'Red-haired bridal model with a soft updo and a white rose', 1200, 1398), 13: ('style-13.webp', 'Bride and bridesmaids with occasion hairstyles', 1047, 1321), 14: ('style-14.webp', 'Bride with a textured updo and a bouquet of white flowers', 1067, 1600), 15: ('style-15.webp', 'Bride with softly styled hair and a flowing white wedding dress', 1066, 1600), 16: ('home-cropped-16.webp', 'Blonde curled updo with loose face-framing strands', 800, 1600), 17: ('home-cropped-17.webp', 'Half-up hairstyle with soft highlighted waves', 800, 1600), 18: ('home-cropped-18.webp', 'Blonde ponytail with soft waves and face-framing curls', 800, 1600), 'training-1': ('training-01.webp', 'Student celebrating completion of one-to-one hairstyling training beside her model', 1200, 1600), 'training-2': ('training-02.webp', 'Photographing a blonde bubble braid during training', 1200, 1600), 'training-3': ('training-03.webp', 'Hands-on practice creating a textured brunette updo', 737, 1600), 'training-4': ('training-04.webp', 'Finishing a brunette updo with hairspray during training', 737, 1600), 'training-5': ('training-05.webp', 'Capturing a blonde updo created in a training session', 1200, 1600), 'training-6': ('training-06.webp', 'Practising a long bubble braid during one-to-one training', 737, 1600)}
new_photos.update({
 'bridal-outdoors': ('bridal-outdoors.jpg', 'Three bridesmaids showing a curled updo, a low bun and a half-up style', 738, 1600),
 'bridal-party': ('bridal-party.jpg', 'Bride and three bridesmaids smiling together on the wedding morning', 1800, 1200),
 'bridal-window': ('bridal-window.jpg', 'Four bridesmaids with textured updos looking out of a window', 738, 1600),
})

def photo(number, cls='', eager=False):
 if number in new_photos:
  name,alt,width,height=new_photos[number]
 else:
  name=f'style-{number:02}.webp' if isinstance(number,int) else 'derby-salon.webp'
  alt=photo_alts[number] if isinstance(number,int) else 'Livia’s private Derby home salon with styling chair, illuminated mirror and seating'
  width,height=(737,1600) if number==9 else (1200,1600)
 loading='eager' if eager else 'lazy'
 priority=' fetchpriority="high"' if eager else ''
 img=f'<img tabindex="0" role="button" aria-label="Enlarge photo: {escape(alt)}" class="{cls}" src="assets/photos/{name}" alt="{escape(alt)}" width="{width}" height="{height}" loading="{loading}" decoding="async"{priority}>'
 if number in (16,17,18,'training-4','training-6'):
  zoom=' deep-frame' if number=='training-6' else ''
  return '<span class="photo-frame'+zoom+'">'+img+'</span>'
 return img
def photo_strip(numbers, cls='', eager=False):
 return '<div class="original-strip '+cls+'">'+''.join('<div class="strip-item">'+photo(n,eager=eager)+'</div>' for n in numbers)+'</div>'

def contact(title,txt,btn,href): return f'<section class="contact"><span class="eyebrow">LET’S CREATE SOMETHING BEAUTIFUL</span><h2>{title}</h2><p>{txt}</p>{button(btn,href)}</section>'
analytics=(Path(__file__).resolve().parent/'analytics.html').read_text()
site_url='https://www.updosbylivx.co.uk/'
nav=[('index.html','Home'),('hairstyling.html','Hairstyling'),('training.html','1-to-1 Training')]
def page(file,title,desc,body):
 canonical=site_url+('' if file=='index.html' else file)
 links=''.join('<a href="'+f+'"'+(' aria-current="page"' if f==file else '')+'>'+label+'</a>' for f,label in nav)
 html=f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{desc}"><link rel="canonical" href="{canonical}"><meta name="theme-color" content="#c2b2a2"><title>{title} | updosbylivx</title><link rel="stylesheet" href="assets/style.css?v={asset_version['style.css']}"><script src="assets/site.js?v={asset_version['site.js']}" defer></script></head><body class="{file.removesuffix('.html')}"><a class="skip" href="#main">Skip to content</a><div class="topline">BRIDAL & OCCASION HAIR · ONE-TO-ONE EDUCATION · DERBY</div><header><a class="wordmark" href="index.html" aria-label="updosbylivx home">updos<span>bylivx</span><small>HAIR STYLING & EDUCATION</small></a><button class="menu" aria-expanded="false" aria-controls="navigation">Menu</button><nav id="navigation" aria-label="Main navigation">{links}<a class="nav-contact" href="{ig}">Enquire with Liv</a></nav></header><main id="main">{body}</main><footer><a class="wordmark" href="index.html">updos<span>bylivx</span></a><p>Bridal hair. Special occasions. Skills to make your own.</p><div>{links}</div><div class="foot-bottom"><span>© {2026} updosbylivx · Derby, UK</span><a href="{ig}">Instagram @updosbylivx</a><span>Website by The Website Mill</span></div></footer><dialog class="photo-viewer" aria-label="Enlarged photo"><div class="photo-viewer-tools"><button type="button" class="photo-zoom" aria-pressed="false">Zoom in</button><button type="button" class="photo-close" aria-label="Close enlarged photo">Close ×</button></div><div class="photo-viewer-canvas"><img alt=""></div><p class="photo-viewer-caption"></p></dialog>{analytics}</body></html>'''
 (out/file).write_text(html)

# Transcribed from client-supplied Instagram reviews, 30 November 2026.
# Names are used only where visible in the account handle; unnamed messages stay anonymous.
reviews = {
 'sophie': ('Sophie · Instagram', 'the best !! the hair always stays so secure and it looks perfect every time🤍'),
 'abbie': ('Abbie · Instagram', 'The absolute best at updos!! The nicest girl ever as well 💕xxx'),
 'dels': ('@_dels.19_ · Training', 'I trained with Liv in March! I recommend her to everybody she helped me so much!'),
 'daisy': ('Daisy · Training', 'Liv is honestly amazing and so lovely. If you’re thinking about training with her do it <3'),
 'molly': ('Molly · Training', 'Amazing at what you do and teaching so clearly how to do it!'),
 'frankie': ('Frankie · Instagram', 'I have my hair done with Liv for any occasion I would never go anywhere else truly the BEST'),
 'bridal': ('Bridal client', 'Liv did my bridesmaids and my hair for my wedding , she is amazing! I would highly recommend. Our hair looked incredible and my hair lasted all day and night with no touch ups needed ❤️ loved it! Thank you x'),
 'saturday': ('Hairstyling client', 'Thankyou so so much for Saturday, I absolutely loved my hair and the girls looked incredible 🥹'),
 'advice': ('Hairstyling client · Instagram', 'Always LOVE my hair & Liv will give advice for best styles. Wouldn’t go anywhere else🤍'),
 'ella': ('Ella · Instagram', 'So friendly and kind, knew what would look right for me and my outfit, recommend all the time x'),
 'updo': ('Hairstyling client', 'I absolutely loved my updo and was so happy with how it turned out. You took your time and made sure everything was perfect. The pins were so secure and didn’t hurt or feel uncomfortable at all. You did such an amazing job, and I’d definitely recommend you to anyone looking to get their hair done!'),
 'blowdry': ('Hairstyling client', 'I’ve had both bouncy blow drys and updos done by Liv, and she never disappoints!😍 She always does such an amazing job. She’s such a lovely person, and the atmosphere is always so welcoming and friendly. Would 100% recommend!❤️'),
 'maria': ('@mariaxhair · Instagram', 'The best!! Such a genuinely lovely girl & makes everything so straight forward 🫶'),
 'tori': ('Tori · Instagram', 'I have never seen talent like it, highly highly recommend ✨✨✨'),
}
def review_card(key):
 author, quote=reviews[key]
 return '<figure class="review-card"><span class="review-mark" aria-hidden="true">“</span><blockquote><p>'+escape(quote)+'</p></blockquote><figcaption>'+escape(author)+'</figcaption></figure>'
def testimonials(title, keys, ident, more=(), links=False):
 cards=''.join(review_card(k) for k in keys)
 extra='<details class="more-reviews"><summary>More kind words</summary><div class="review-grid">'+''.join(review_card(k) for k in more)+'</div></details>' if more else ''
 actions='<div class="review-links"><a class="text-link" href="hairstyling.html#kind-words">Hairstyling reviews</a><a class="text-link" href="training.html#student-reviews">Training reviews</a></div>' if links else ''
 return '<section class="testimonials" id="'+ident+'"><div class="reviews-heading"><span class="eyebrow">KIND WORDS, SHARED BY YOU</span><h2>'+title+'</h2><p>Messages from Liv’s clients and students.</p></div><div class="review-grid">'+cards+'</div>'+extra+actions+'</section>'

page('index.html','Bridal Hair & 1-to-1 Hair Training in Derby','Wedding and occasion hairstyling and personal one-to-one hair training with Livia in Derby. Explore training packages or enquire about your wedding.',f'''
<section class="hero"><div class="hero-copy"><span class="eyebrow">UPDOSBYLIVX · DERBY</span><h1>Beautiful hair.<br><em>For every chapter.</em></h1><p>Wedding mornings, special occasions and your next chapter in hairstyling. Thoughtful styling and personal, one-to-one education with Livia.</p><div class="actions">{button('Explore 1-to-1 training','training.html')}{button('Your wedding hair','hairstyling.html',True)}</div><span class="hero-note">Bridal & occasion hairstyling · Personal, one-to-one education</span></div><div class="hero-art original-hero">{photo_strip([18,17,16],eager=True)}<span class="photo-label">THE ART OF THE UPDO · BY LIVIA</span></div></section>
<section class="intro"><span class="eyebrow">HAIR WITH A PERSONAL TOUCH</span><h2>A style that feels <em>like you.</em></h2><p>From a softly textured bun to a statement ponytail, every style starts with you. Based in Derby, Livia creates occasion hair and shares the techniques behind it in relaxed, individual training sessions.</p></section>
<section class="two-paths"><a class="path" href="training.html"><span class="eyebrow">LEARN WITH LIV</span><h2>Your next chapter<br><em>starts here.</em></h2><p>Hands-on, one-to-one training. Choose the styles you love, learn at your own pace and leave with practical skills to build on.</p><span class="text-link">Discover the training</span></a><a class="path rose" href="hairstyling.html"><span class="eyebrow">STYLED BY LIV</span><h2>For your<br><em>special moments.</em></h2><p>Bridal and occasion hairstyling, from wedding mornings with your favourite people to a celebration worth dressing up for.</p><span class="text-link">Explore hairstyling</span></a></section>
<section class="gallery-carousel" aria-label="Hairstyles by Livia" aria-roledescription="carousel"><div class="gallery-window"><div class="gallery-track"><div class="gallery-group">{''.join('<div class="hair-detail">'+photo(n)+'</div>' for n in [1,2,3,4,6,7,10,11])}</div></div></div></section><section class="about about-with-portrait"><div><span class="eyebrow">MEET YOUR STYLIST & EDUCATOR</span><h2>Meet <em>Livia.</em></h2><p>Over the past two years, I’ve styled hair for Miss Great Britain, been part of many wedding mornings and trained women who have gone on to build successful hairstyling businesses.</p><p>I love both sides of my work: creating a look you feel wonderful in, and helping you understand how to create it yourself. My training is personal, practical and shaped around you.</p><a class="text-link" href="training.html">Learn with me</a></div><img class="about-portrait" src="assets/photos/meet-liv.jpg" alt="Black-and-white portrait of Livia" width="900" height="1600" loading="lazy" decoding="async"></section>
{testimonials('A little <em>client love.</em>', ['bridal','daisy','maria'], 'client-love', links=True)}
{contact('Let’s find your next chapter.','Looking to learn a new skill or have your hair styled for a special occasion? Send me a message on Instagram.','Enquire on Instagram',ig)}''')
page('hairstyling.html','Wedding & Occasion Hair in Derby','Bridal and occasion hairstyling with Livia. Based in Derby, with wedding travel up to three hours and mobile appointments for groups of three or more.',f'''
<section class="page-heading"><span class="eyebrow">BRIDAL & OCCASION HAIRSTYLING</span><h1>For moments<br><em>you’ll remember.</em></h1><p>Beautifully styled hair for your wedding day, your favourite celebrations and everything you’ve been looking forward to.</p></section>
<div class="wide-photo originals-wide">{photo_strip(['bridal-outdoors','bridal-party','bridal-window'],'bridal-strip',eager=True)}</div>
<section class="service-grid"><div><span class="eyebrow">YOUR WEDDING MORNING</span><h2>Something special.<br><em>Entirely you.</em></h2></div><div><p>Your dress, your people, your moment. Let’s create a bridal hairstyle that brings it all together, whether you love a soft low bun, a romantic half-up style or something with a little more statement.</p><p>Based in Derby, I travel to weddings up to three hours from DE22 4AF. Bridal quotes are personalised to your plans.</p>{button('Request a bridal quote',bridal)}<p class="small">Complete my bridal enquiry form with your date and wedding details.</p></div></section>
<section class="photo-story bridal-story"><div class="section-top"><div><span class="eyebrow">REAL WEDDINGS</span><h2>Beautiful hair.<br><em>Unforgettable days.</em></h2></div></div><div class="bridal-photo-grid">{''.join(photo(n) for n in [15,14,13,12])}</div></section>
<section class="occasion"><div><span class="eyebrow">OCCASION HAIR</span><h2>A reason to<br><em>dress up.</em></h2><p>Proms, parties and special occasions deserve beautiful hair too. Message me with your date and the look you have in mind, and I’ll send availability and pricing.</p>{button('Enquire about occasion hair',ig,True)}</div><div class="details-panel"><h3>A little before you book</h3><dl><dt>At the salon</dt><dd>Appointments at my home salon in Derby. The full address is shared once you book.</dd><dt>Coming to you</dt><dd>Mobile occasion appointments are available for groups of three or more.</dd><dt>Securing your wedding date</dt><dd>A £50 non-refundable deposit secures your wedding booking.</dd><dt>Occasion appointments</dt><dd>No deposit is required for normal hairstyling appointments. Prices are provided when you enquire.</dd></dl></div></section>
{testimonials('Hair to <em>feel wonderful in.</em>', ['sophie','bridal','updo'], 'kind-words', more=['abbie','frankie','advice','ella','blowdry','tori','saturday'])}
{contact('Your date. Your style.','For wedding hair, share your plans through my bridal enquiry form. For other occasions, find me on Instagram.','Start your bridal enquiry',bridal)}''')
packages=[('The Basic','155','1 style','Approximately 2 hours'),('Just the 2','230','2 styles','Approximately 3½ hours'),('The 3 Package','270','3 styles','Timing arranged with Livia'),('The Signature Collection','350','4 styles','Timing arranged with Livia')]
cards=''.join(f'<article class="package"><span class="eyebrow">{n}</span><h3>{num}</h3><p class="price">£{price}</p><p class="timing">{time}</p><p>Personal, hands-on tuition at your own pace.</p>{button("Enquire about this package",ig,True)}</article>' for n,price,num,time in packages)
page('training.html','1-to-1 Hairstyling Training in Derby','Personal one-to-one hairstyling training in Derby, from £155. Beginners welcome. Equipment, starter kit, completion certificate and ongoing support included.',f'''
<section class="training-hero"><div><span class="eyebrow">ONE-TO-ONE HAIR EDUCATION · DERBY</span><h1>Learn the art.<br><em>Find your confidence.</em></h1><p>A day dedicated to you. Personal, hands-on hairstyling training, whether you’re starting from the beginning or refining your technique.</p>{button('Find your training package','#packages')}<p class="small">No previous experience needed. Everything provided.</p></div><div class="training-art salon-art">{photo("salon", "salon-photo", eager=True)}<span class="photo-label">YOUR PACE. YOUR POTENTIAL.</span></div></section>
<section class="intro compact"><span class="eyebrow">A LITTLE SPACE TO LEARN</span><h2>Just you, me<br><em>and the styles you love.</em></h2><p>Train in my home salon in Derby, with my full attention throughout. We can pause, repeat a step and practise until it feels clearer — without the pressure of a large class.</p></section>
<section class="packages-section" id="packages"><div class="section-top"><div><span class="eyebrow">CHOOSE YOUR DAY</span><h2>Make it <em>your own.</em></h2></div><p>Choose how many styles you’d like to learn.<br>All packages include the essentials below.<br>A £30 deposit secures your training booking.</p></div><div class="packages">{cards}</div></section>
<section class="style-section"><div class="style-copy"><span class="eyebrow">THE STYLE COLLECTION</span><h2>What will<br><em>you create?</em></h2><p>Build your session around your favourites. Let me know which styles you’d love to learn when you enquire.</p>{photo("training-3","training-style-photo")}</div><ul class="styles"><li>Ponytail</li><li>Low bun</li><li>Half up, half down</li><li>Mermaid braid</li><li>Bubble braid</li><li>Pammy bun</li><li>French twist into Pammy bun</li></ul></section>
<section class="photo-story training-story"><div class="section-top"><div><span class="eyebrow">INSIDE A TRAINING DAY</span><h2>Hands-on learning.<br><em>Moments of confidence.</em></h2></div><p>A look at practical sessions, finished styles and proud moments with Liv’s students.</p></div><div class="training-photo-grid">{''.join(photo('training-'+str(n)) for n in [6,4,3,5,2,1])}</div></section>
<section class="included"><span class="eyebrow">MORE THAN A HAIRSTYLE</span><h2>Everything to <em>get you started.</em></h2><div class="included-grid"><article><h3>The practical essentials</h3><p>All equipment is provided on the day, plus a starter kit to take away. Hot tools are not included in the take-home kit.</p></article><article><h3>Knowledge beyond the style</h3><p>Product knowledge, styling theory, content tips, social media pointers and pricing guidance, plus a product link list after your session.</p></article><article><h3>Support as you grow</h3><p>Content created during your lesson, a certificate of completion and ongoing support from me after your training.</p></article></div><p class="certificate">Your certificate recognises completion of training with Livia. These courses are not formally accredited qualifications.</p></section>
<section class="faq"><div><span class="eyebrow">BEFORE YOUR TRAINING DAY</span><h2>A few helpful <em>details.</em></h2></div><div><details><summary>Do I need any experience?</summary><p>No. Sessions suit beginners building a foundation as well as stylists looking to refine their technique. We’ll work at your pace.</p></details><details><summary>Do I need to bring anything?</summary><p>All equipment is provided for training. You’ll also receive a starter kit without hot tools, a product link list and a certificate of completion.</p></details><details><summary>Can I bring my own model?</summary><p>Yes — just let me know when booking. Models can have extensions. Bringing someone with plenty of hair will help you make the most of the session. If you need help finding a model, let me know in advance.</p></details><details><summary>Where does training take place?</summary><p>At my home salon in Derby, DE22 4AF. Your full address details are shared when you book.</p></details><details><summary>How long will my session last?</summary><p>As a guide, one style usually takes around two hours and two styles around three and a half hours. Timing varies with your chosen styles and pace; we’ll agree the details when booking.</p></details><details><summary>How do I book or reschedule?</summary><p>Message @updosbylivx on Instagram with the package, styles and dates you have in mind. A £30 deposit is required to secure your training booking. Please give at least three days’ notice if you need to reschedule.</p></details></div></section>
{testimonials('From the girls <em>who’ve trained with Liv.</em>', ['dels','daisy','molly'], 'student-reviews')}
{contact('A new skill starts<br>with a conversation.','Send me your preferred package, the styles you love and a few dates that work for you. We’ll plan your day together.','Book your training on Instagram',ig)}''')
print('Created exactly three HTML pages')

# Only publish branded, canonical page URLs in the sitemap.
sitemap_urls=[site_url+('' if file=='index.html' else file) for file,_ in nav]
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+u+'</loc></url>\n' for u in sitemap_urls)+'</urlset>\n')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+site_url+'sitemap.xml\n')
