from django.db import models
from django.db.migrations.state import ModelState, ProjectState
from django.test import TestCase
from django.test.utils import isolate_apps
from django.contrib.auth.models import User


class ModelPrefixTestCase(TestCase):
    def test_model_prefix(self):
        """Check if the table prefix that is set in the settings is being used"""
        table_name = User.objects.model._meta.db_table
        self.assertEqual(table_name, "foo_auth_user")

    @isolate_apps("testapp")
    def test_model_defined_prefix(self):
        """Check if the prefix of the model takes precedence over the one from the settings"""

        class Example(models.Model):
            class Meta:
                app_label = "testapp"
                db_prefix = "bar_"

        self.assertEqual(Example._meta.db_table, "bar_testapp_example")

    @isolate_apps("testapp")
    def test_model_defined_prefix_in_migrations(self):
        """Check if migrations keep the prefix of the model, also for a custom table name"""

        class Prefixed(models.Model):
            class Meta:
                app_label = "testapp"
                db_prefix = "bar_"
                db_table = "custom"

        class Unprefixed(models.Model):
            class Meta:
                app_label = "testapp"
                db_prefix = None

        for model, prefix, table_name in (
            (Prefixed, "bar_", "bar_custom"),
            (Unprefixed, None, "testapp_unprefixed"),
        ):
            with self.subTest(model=model.__name__):
                model_state = ModelState.from_model(model)
                self.assertIn("db_prefix", model_state.options)
                self.assertEqual(model_state.options["db_prefix"], prefix)

                state = ProjectState()
                state.add_model(model_state)
                migration_model = state.apps.get_model("testapp", model.__name__)
                self.assertEqual(migration_model._meta.db_table, table_name)
