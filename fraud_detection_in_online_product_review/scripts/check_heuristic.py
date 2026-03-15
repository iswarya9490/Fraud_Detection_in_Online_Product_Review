review = "This product is terrible, it broke immediately and the seller refused a refund. It is a scam.\r\n\r\n"
keywords = ['scam', 'fake', 'fraud', 'counterfeit', 'ripoff', 'paid', 'spam']
print('contains scam?', 'scam' in review.lower())
print('contains any keyword?', any(k in review.lower() for k in keywords))
print('repr', repr(review))
