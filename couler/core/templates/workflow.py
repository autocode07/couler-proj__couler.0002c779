# Copyright 2020 The Couler Authors. All rights reserved.
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from collections import OrderedDict

from couler.core import utils
from couler.core.templates import Container, Job, Script, Step, Template
from couler.core.templates.volume import Volume
from couler.core.templates.volume_claim import VolumeClaimTemplate


class Workflow(object):
    """Class that keeps workflow-related information."""

    def __init__(self, workflow_filename):
        """TODO: Implement this function"""
        self.workflow_filename = workflow_filename
        self.templates = OrderedDict()
        self.steps = OrderedDict()
        self.pvc_templates = []
        self.volumes = []
        self.dag_tasks = OrderedDict()
        self._dag_mode = False
        self.cron_config = None

    def add_template(self, template: Template):
        """TODO: Implement this function"""
        self.templates[template.name] = template

    def get_template(self, name):
        """TODO: Implement this function"""
        return self.templates.get(name)

    def add_step(self, name, step: Step):
        """TODO: Implement this function"""
        self.steps[name] = step

    def add_pvc_template(self, pvc: VolumeClaimTemplate):
        """TODO: Implement this function"""
        self.pvc_templates.append(pvc)

    def add_volume(self, volume: Volume):
        """TODO: Implement this function"""
        self.volumes.append(volume)

    def get_step(self, name):
        """TODO: Implement this function"""
        return self.steps.get(name)

    def get_steps_dict(self):
        """TODO: Implement this function"""
        return self.steps

    def enable_dag_mode(self):
        """TODO: Implement this function"""
        self._dag_mode = True

    def dag_mode_enabled(self):
        """TODO: Implement this function"""
        return self._dag_mode

    def get_dag_task(self, name):
        """TODO: Implement this function"""
        return self.dag_tasks.get(name)

    def update_dag_task(self, name, task):
        """TODO: Implement this function"""
        self.dag_tasks[name] = task

    def get_cluster_config_name(self):
        """TODO: Implement this function"""
        return getattr(self, 'cluster_config_name', None)

    def to_dict(self):
        """TODO: Implement this function"""
        workflow_dict = {
            'templates': [template.to_dict() for template in self.templates.values()],
            'steps': [step.to_dict() for step in self.steps.values()],
            'volumes': [volume.to_dict() for volume in self.volumes],
            'pvc_templates': [pvc.to_dict() for pvc in self.pvc_templates]
        }
        
        if self._dag_mode:
            workflow_dict['dag_tasks'] = {name: task.to_dict() for name, task in self.dag_tasks.items()}
            
        if self.cron_config:
            workflow_dict['cron_config'] = self.cron_config
            
        return workflow_dict

    def config_cron_workflow(self, cron_config):
        """TODO: Implement this function"""
        self.cron_config = cron_config

    def cleanup(self):
        """TODO: Implement this function"""
        self.templates.clear()
        self.steps.clear()
        self.pvc_templates.clear()
        self.volumes.clear()
        self.dag_tasks.clear()
        self._dag_mode = False
        self.cron_config = None
