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


from couler.core import states
from couler.core.constants import WFStatus


def set_exit_handler(status, exit_handler):
    """
    Configure the workflow handler
    Status would be: Succeeded, Failed, or Error.
    Each status invokes one exit_handler function.
    https://github.com/argoproj/argo/blob/master/examples/exit-handlers.yaml
    """
    # Validate status is one of the supported workflow statuses
    valid_statuses = [WFStatus.Succeeded, WFStatus.Failed, WFStatus.Error]
    if status not in valid_statuses:
        raise ValueError(f"Invalid status: {status}. Must be one of {valid_statuses}")
    
    # Get or initialize exit handlers in the workflow state
    if not hasattr(states._get_workflow(), 'exit_handlers'):
        states._get_workflow().exit_handlers = {}
    
    # Set the exit handler for the specified status
    states._get_workflow().exit_handlers[status] = exit_handler
