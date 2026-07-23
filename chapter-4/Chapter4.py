#!/usr/bin/env python
# coding: utf-8

# In[1]:


############## PLEASE RUN THIS CELL FIRST! ###################

# import everything and define a test runner function
from importlib import reload
from helper import run
import ecc
import helper


# ### Exercise 1
# 
# Find the uncompressed SEC format for the Public Key where the Private Key secrets are:
# 
# * 5000
# * \\(2018^{5}\\)
# * 0xdeadbeef12345

# In[2]:


# Exercise 1

from ecc import PrivateKey

for secret in (5000, 2018**5, 0xdeadbeef12345):
    print(PrivateKey(secret).point.sec(compressed=False).hex())


# ### Exercise 2
# 
# Find the Compressed SEC format for the Public Key where the Private Key secrets are:
# 
# * 5001
# * \\(2019^{5}\\)
# * 0xdeadbeef54321

# In[3]:


# Exercise 2

from ecc import PrivateKey

for secret in (5001, 2019**5, 0xdeadbeef54321):
    print(PrivateKey(secret).point.sec(compressed=True).hex())


# ### Exercise 3
# 
# Find the DER format for a signature whose `r` and `s` values are:
# 
# * r =
# 
# `0x37206a0610995c58074999cb9767b87af4c4978db68c06e8e6e81d282047a7c6`
# 
# * s =
# 
# `0x8ca63759c1157ebeaec0d03cecca119fc9a75bf8e6d0fa65c841c8e2738cdaec`

# In[4]:


# Exercise 3

from ecc import Signature

r = 0x37206a0610995c58074999cb9767b87af4c4978db68c06e8e6e81d282047a7c6
s = 0x8ca63759c1157ebeaec0d03cecca119fc9a75bf8e6d0fa65c841c8e2738cdaec
print(Signature(r, s).der().hex())


# ### Exercise 4
# 
# Convert the following hex to binary and then to Base58:
# 
# * `7c076ff316692a3d7eb3c3bb0f8b1488cf72e1afcd929e29307032997a838a3d`
# * `eff69ef2b1bd93a66ed5219add4fb51e11a840f404876325a1e8ffe0529a2c`
# * `c7207fee197d27c618aea621406f6bf5ef6fca38681d82b2f06fddbdce6feab6`

# In[5]:


# Exercise 4

from helper import encode_base58

for h in ('7c076ff316692a3d7eb3c3bb0f8b1488cf72e1afcd929e29307032997a838a3d',
          'eff69ef2b1bd93a66ed5219add4fb51e11a840f404876325a1e8ffe0529a2c',
          'c7207fee197d27c618aea621406f6bf5ef6fca38681d82b2f06fddbdce6feab6'):
    print(encode_base58(bytes.fromhex(h)))


# ### Exercise 5
# 
# Find the address corresponding to Public Keys whose Private Key secrets are:
# 
# * 5002 (use uncompressed SEC, on testnet)
# * \\(2020^{5}\\) (use compressed SEC, on testnet)
# * 0x12345deadbeef (use compressed SEC on mainnet)

# In[6]:


# Exercise 5

from ecc import PrivateKey

print(PrivateKey(5002).point.address(compressed=False, testnet=True))
print(PrivateKey(2020**5).point.address(compressed=True, testnet=True))
print(PrivateKey(0x12345deadbeef).point.address(compressed=True, testnet=False))


# ### Exercise 6
# 
# Find the WIF for Private Key whose secrets are:
# 
# * 5003 (compressed, testnet)
# * \\(2021^{5}\\) (uncompressed, testnet)
# * 0x54321deadbeef (compressed, mainnet)

# In[7]:


# Exercise 6

from ecc import PrivateKey

print(PrivateKey(5003).wif(compressed=True, testnet=True))
print(PrivateKey(2021**5).wif(compressed=False, testnet=True))
print(PrivateKey(0x54321deadbeef).wif(compressed=True, testnet=False))


# ### Exercise 7
# 
# Write a function `little_endian_to_int` which takes Python bytes, interprets those bytes in Little-Endian and returns the number.
# 
# #### Make [this test](/edit/code-ch04/helper.py) pass: `helper.py:HelperTest:test_little_endian_to_int`

# In[8]:


# Exercise 7

reload(helper)
run(helper.HelperTest("test_little_endian_to_int"))


# ### Exercise 8
# 
# Write a function `int_to_little_endian` which does the reverse of the last exercise.
# 
# #### Make [this test](/edit/code-ch04/helper.py) pass: `helper.py:HelperTest:test_int_to_little_endian`

# In[9]:


# Exercise 8

reload(helper)
run(helper.HelperTest("test_int_to_little_endian"))


# ### Exercise 9
# 
# Create a testnet address for yourself using a long secret that only you know. This is important as there are bots on testnet trying to steal testnet coins. Make sure you write this secret down somewhere! You will be using the secret later to sign Transactions.

# In[10]:


# Exercise 9

from ecc import PrivateKey
from helper import hash256, little_endian_to_int

passphrase = b'antigravity@gemini.com some secret only you know'
secret = little_endian_to_int(hash256(passphrase))
pk = PrivateKey(secret)
print(pk.point.address(testnet=True))

