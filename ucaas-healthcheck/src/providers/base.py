from abc import ABC,abstractmethod
class ProviderBase(ABC):
  @abstractmethod
  def fetch_calls(self,days:int=7):...
