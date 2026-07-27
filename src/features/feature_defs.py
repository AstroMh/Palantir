"""
Feature definitions matching NSL-KDD dataset
41 features divided into 3 categories

"""

BASIC_FEATURES = [
    'duration',           # Length of connection (seconds)
    'protocol_type',      # TCP, UDP, ICMP
    'service',           # Network service (http, smtp, etc.)
    'flag',              # Connection status (SF, S0, etc.)
    'src_bytes',         # Bytes from source to destination
    'dst_bytes',         # Bytes from destination to source
    'land',              # 1 if src=dest IP and port, else 0
    'wrong_fragment',    # Number of wrong fragments
    'urgent'             # Number of urgent packets
]

CONTENT_FEATURES = [
    'hot',               # Number of "hot" indicators
    'num_failed_logins', # Number of failed login attempts
    'logged_in',         # 1 if logged in, else 0
    'num_compromised',   # Number of compromised conditions
    'root_shell',        # 1 if root shell obtained, else 0
    'su_attempted',      # 1 if su attempted, else 0
    'num_root',          # Number of root accesses
    'num_file_creations',# Number of file creation operations
    'num_shells',        # Number of shell prompts
    'num_access_files',  # Number of access files
    'num_outbound_cmds', # Number of outbound commands
    'is_host_login',     # 1 if host login, else 0
    'is_guest_login'     # 1 if guest login, else 0
]

TRAFFIC_FEATURES = [
    'count',             # Connections to same host in 2 seconds
    'srv_count',         # Connections to same service in 2 seconds
    'serror_rate',       # % of connections with SYN errors
    'srv_serror_rate',   # % of connections with SYN errors (same service)
    'rerror_rate',       # % of connections with REJ errors
    'srv_rerror_rate',   # % of connections with REJ errors (same service)
    'same_srv_rate',     # % of connections to same service
    'diff_srv_rate',     # % of connections to different services
    'srv_diff_host_rate',# % of connections to different hosts (same service)
    'dst_host_count',    # Connections to same dest host
    'dst_host_srv_count',# Connections to same dest host and service
    'dst_host_same_srv_rate', # % to same service (dest host)
    'dst_host_diff_srv_rate', # % to different services (dest host)
    'dst_host_same_src_port_rate', # % same src port (dest host)
    'dst_host_srv_diff_host_rate', # % different hosts (same service)
    'dst_host_serror_rate', # % SYN errors (dest host)
    'dst_host_srv_serror_rate', # % SYN errors (same service, dest)
    'dst_host_rerror_rate', # % REJ errors (dest host)
    'dst_host_srv_rerror_rate' # % REJ errors (same service, dest)
]

ALL_FEATURES = BASIC_FEATURES + CONTENT_FEATURES + TRAFFIC_FEATURES

CATEGORICAL_FEATURES = ['protocol_type', 'service', 'flag']

NUMERICAL_FEATURES = [f for f in ALL_FEATURES if f not in CATEGORICAL_FEATURES]

TARGET_COLUMN = 'label'

if __name__ == "__main__":
    print(f"Total features: {len(ALL_FEATURES)}")
    print(f"Categorical: {len(CATEGORICAL_FEATURES)}")
    print(f"Numerical: {len(NUMERICAL_FEATURES)}")
