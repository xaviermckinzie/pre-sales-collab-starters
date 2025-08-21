from .base import ProviderBase
class WebexProvider(ProviderBase):
  def fetch_calls(self,days:int=7):
    raise NotImplementedError('Stub')
