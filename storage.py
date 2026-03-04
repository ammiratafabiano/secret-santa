import logging
import pickle

from costants import DATA_DIR

logger = logging.getLogger(__name__)

USERS_FILE = DATA_DIR / "users.p"
GROUPS_FILE = DATA_DIR / "groups.p"
REPORT_FILE = DATA_DIR / "report.p"


class Storage:
    def __init__(self):
        self._users = []
        self._groups = []
        self._report = Report()
        self.load_users()
        self.load_groups()
        self.load_report()

    def save_users(self, users):
        try:
            self._users = users
            with open(USERS_FILE, 'wb') as f:
                pickle.dump(self._users, f)
            return self._users
        except Exception:
            logger.exception("Error saving users")
            return []

    def load_users(self):
        try:
            with open(USERS_FILE, 'rb') as f:
                self._users = pickle.load(f)
            return self._users
        except FileNotFoundError:
            return self.save_users(self._users)
        except Exception:
            logger.exception("Error loading users")
            return []

    def save_groups(self, groups):
        try:
            self._groups = groups
            with open(GROUPS_FILE, 'wb') as f:
                pickle.dump(self._groups, f)
            return self._groups
        except Exception:
            logger.exception("Error saving groups")
            return []

    def load_groups(self):
        try:
            with open(GROUPS_FILE, 'rb') as f:
                self._groups = pickle.load(f)
            return self._groups
        except FileNotFoundError:
            return self.save_groups(self._groups)
        except Exception:
            logger.exception("Error loading groups")
            return []

    def save_report(self, report):
        try:
            self._report = report
            with open(REPORT_FILE, 'wb') as f:
                pickle.dump(self._report, f)
            return self._report
        except Exception:
            logger.exception("Error saving report")
            return Report()

    def load_report(self):
        try:
            with open(REPORT_FILE, 'rb') as f:
                self._report = pickle.load(f)
            return self._report
        except FileNotFoundError:
            return self.save_report(self._report)
        except Exception:
            logger.exception("Error loading report")
            return Report()


class Report:
    def __init__(self):
        self.n_completed_groups = 0


storage = Storage()
