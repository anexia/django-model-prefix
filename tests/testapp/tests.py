from django.db import models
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
