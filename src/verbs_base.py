

def auto_str(cls):
    def __str__(self):
        return '%s(%s)' % (
            type(self).__name__,
            ', '.join('\t%s=%s\n' % item for item in vars(self).items())
        )
    cls.__str__ = __str__
    return cls

@auto_str
class Verb:
  
  conditional_override = None
  
  def __init__(self, root, infinitive, family, meaning):
    self.root = root
    self.infinitive = infinitive
    self.family = family
    self.meaning = meaning
    
  def set_future(self, first, second, third):
    self.future = {}
    self.future["first"] = first
    self.future["second"] = second
    self.future["third"] = third
  
  def set_present(self, first, second, third):
    self.present = {}
    self.present["first"] = first
    self.present["second"] = second
    self.present["third"] = third
  
  def set_past(self, first, second, third):
    self.past = {}
    self.past["first"] = first
    self.past["second"] = second
    self.past["third"] = third

  def set_continious(self, first, second, third):
    self.continious = {}
    self.continious["first"] = first
    self.continious["second"] = second
    self.continious["third"] = third
  
  def get_conditional_tense(self):
    if self.conditional_override is not None:
        return self.conditional_override
    return self.root + "le"
  
  def get_to_tense(self):
    return self.root + "te"

  def get_future_tense(self, person):
    return self.future[person]
  
  def get_past_tense(self, person):
    return self.past[person]
  
  def get_continious_tense(self, person):
    return self.continious[person]
  
  def get_present_tense(self, person):
    return self.present[person]
  


verbs = []

if __name__ == "__main__":
    from verbs.or_verbs import kora
    assert(kora.get_future_tense("first") == "korbo"), kora.get_future_tense("first")
    assert(kora.get_future_tense("second") == "korbe")
    assert(kora.get_future_tense("third") == "korbe")
    
    assert(kora.get_present_tense("first") == "kawri"), kora.get_present_tense("first")
    assert(kora.get_present_tense("second") == "koro")
    assert(kora.get_present_tense("third") == "kore")    
    
    assert(kora.get_continious_tense("first") == "korchi")
    assert(kora.get_continious_tense("second") == "korcho")
    assert(kora.get_continious_tense("third") == "korche")
    
    assert(kora.get_past_tense("first") == "korechi")
    assert(kora.get_past_tense("second") == "korecho")
    assert(kora.get_past_tense("third") == "koreche")
    
    assert(kora.get_conditional_tense() == "korle")
    assert(kora.get_to_tense() == "korte")

    print (str(kora))
    
    
    
    
    
    
    
    
    