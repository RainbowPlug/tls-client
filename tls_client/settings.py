from typing_extensions import Literal, TypeAlias

# https://github.com/bogdanfinn/tls-client/blob/master/profiles/profiles.go
ClientIdentifiers: TypeAlias = Literal[
    # Chrome
    "chrome_103",
    "chrome_104",
    "chrome_105",
    "chrome_106",
    "chrome_107",
    "chrome_108",
    "chrome_109",
    "chrome_110",
    "chrome_111",
    "chrome_112",
    "chrome_116_PSK",
    "chrome_116_PSK_PQ",
    "chrome_117",
    "chrome_120",
    "chrome_124",
    "chrome_131_PSK",
	"chrome_133",
	"chrome_133_PSK",
	"chrome_144",
	"chrome_144_PSK",
	"chrome_146",
	"chrome_146_PSK",
    # Chrome 150 (built from bogdan master; matches CHROME_VERSION=150 UA)
    "chrome_150",
    "chrome_150_PSK",
    # Chrome 152 (bogdanfinn/tls-client 72add196, 2026-09-02, master only, no
    # tagged release carries it). Matches CHROME_VERSION=152 in bet337's
    # config/browser_config.py, whose _tls_identifier_for() reads THIS list and
    # picks the largest chrome_<n> that is <= the UA major. So adding the two
    # names here is what moves the fleet off the 2-major UA-vs-JA3 gap; nothing
    # in bet337 hand-pins them.
    "chrome_152",
    "chrome_152_PSK",
    "chrome_155",
    # Chrome 156: measured 2026-10-26 identical to chrome_155 on the wire, so
    # the Go profile is defined AS Chrome_155. Listed here so bet337's
    # _tls_identifier_for() resolves CHROME_VERSION=156 to chrome_156 exactly
    # (its gate test asserts chrome_{major}), not a clamp down to chrome_155.
    "chrome_156",
    # Chrome 157/158: Chrome_152 with the trust_anchors (0xca34) IDs SORTED, as
    # real Chrome 157 sends them (measured 2026-11-23 through powhttp, payload
    # byte-equal). 158 aliases 157 in the Go fork. 155/156 above omit 0xca34.
    "chrome_157",
    "chrome_157_PSK",
    "chrome_158",
    "chrome_158_PSK",
    "chrome_159",
    "chrome_159_PSK",
    # Other Chrome profiles present in the master binary
    "chrome_130_PSK",
    "chrome_131",
    # Brave
    "brave_146",
    "brave_146_PSK",
    # Safari
    "safari_15_6_1",
    "safari_16_0",
    # iOS (Safari)
    "safari_ipad_15_6",
    "safari_ios_15_5",
    "safari_ios_15_6",
    "safari_ios_16_0",
    "safari_ios_17_0",
    "safari_ios_18_0",
    "safari_ios_18_5",
    "safari_ios_26_0",
    # iPadOS (Safari)
    "safari_ios_15_6",
    # FireFox
    "firefox_102",
    "firefox_104",
    "firefox_105",
    "firefox_106",
    "firefox_108",
    "firefox_110",
    "firefox_117",
    "firefox_120",
    "firefox_123",
    "firefox_132",
    "firefox_133",
    "firefox_135",
    "firefox_148",
    # Opera
    "opera_89",
    "opera_90",
    "opera_91",
    # OkHttp4
    "okhttp4_android_7",
    "okhttp4_android_8",
    "okhttp4_android_9",
    "okhttp4_android_10",
    "okhttp4_android_11",
    "okhttp4_android_12",
    "okhttp4_android_13",
    # Custom
    "zalando_ios_mobile",
    "zalando_android_mobile",
    "nike_ios_mobile",
    "nike_android_mobile",
    "cloudscraper",
    "mms_ios",
    "mms_ios_1",
    "mms_ios_2",
    "mms_ios_3",
    "mesh_ios",
    "mesh_ios_1",
    "mesh_ios_2",
    "mesh_android",
    "mesh_android_1",
    "mesh_android_2",
    "confirmed_ios",
    "confirmed_android",
    "confirmed_android_7",
    "confirmed_android_8",
    "confirmed_android_9",
    "confirmed_android_10",
    "confirmed_android_11",
    "confirmed_android_12",
    "confirmed_android_13",
]
