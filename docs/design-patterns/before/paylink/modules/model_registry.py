"""Import all ORM classes so SQLAlchemy metadata and Alembic can discover them."""
from paylink.modules.accounts import models as accounts  # noqa: F401
from paylink.modules.wallet import models as wallet  # noqa: F401
from paylink.modules.catalog import models as catalog  # noqa: F401
from paylink.modules.fees import models as fees  # noqa: F401
from paylink.modules.payments import models as payments  # noqa: F401
from paylink.modules.notifications import models as notifications  # noqa: F401
from paylink.modules.reconciliation import models as reconciliation  # noqa: F401
from paylink.modules.audit import models as audit  # noqa: F401
