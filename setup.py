from setuptools import setup

setup(
    name='passlib',
    version='1.10.0',
    description='Comprehensive password hashing framework supporting over 30 schemes',
    author_email='Eli Collins <elic@assurancetechnologies.com>',
    maintainer_email='Noel <notypecheck@gmail.com>',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Natural Language :: English',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Programming Language :: Python :: 3.15',
        'Programming Language :: Python :: Implementation :: CPython',
        'Topic :: Security :: Cryptography',
        'Topic :: Software Development :: Libraries',
    ],
    extras_require={
        'argon2': [
            'argon2-cffi>=18.2.0',
        ],
        'bcrypt': [
            'bcrypt>=3.1.0',
        ],
        'totp': [
            'cryptography>=43.0.1',
        ],
    },
    packages=[
        'passlib',
        'passlib.crypto',
        'passlib.crypto._blowfish',
        'passlib.crypto.scrypt',
        'passlib.ext',
        'passlib.ext.django',
        'passlib.handlers',
        'passlib.utils',
        'passlib.utils.compat',
    ],
)
