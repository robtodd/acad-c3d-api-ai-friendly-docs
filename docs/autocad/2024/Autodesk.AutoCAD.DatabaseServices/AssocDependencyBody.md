### Description

Abstract base class for deriving custom dependency body classes that implement functionality of custom dependencies.

An object of a class derived from the AssocDependencyBody class is always owned by a parent AssocDependency object. The AssocDependency object has an HardOwnershipId on it and the AssocDependencyBody.OwnerId() of the object returns the ObjectId of its parent AssocDependency object.

Therefore a custom dependency object (in the logical sense of the word "object") is always represented by a pair of physical DBObjects:

* The parent dependency object of the AssocDependency class (or possibly, but less commonly, of a derived class).
* The dependency body object of a custom class derived from the AssocDependencyBody abstract base class.

This factoring out of the functionality of the custom dependencies into separate classes derived from the AssocDependencyBody class, instead of deriving the custom dependency classes directly from the AssocDependency class, allows better handling of the situations when the application code that implements the custom dependency behavior is not available. Only the custom object of the AssocDependencyBody-derived class will become a proxy, but its parent AssocDependency object will always be available and the associative mechanism can still function to some extent.

The abstract AssocDependencyBody base class defines a set of virtual methods named xxxxxxOverride() that correspond to methods named xxxxxx() in the parent AssocDependency class. When a method xxxxxx() is called on the parent dependency object and the dependency object owns an dependency body object, the corresponding xxxxxxOverride() method on the dependency body object is called and it either supersedes or amends the default xxxxxx() implementation, depending on the particular method.

If the dependency object does not own an dependency body object or if the dependency body object does not override the xxxxxxOverride() method, the default implementation in the parent dependency object is performed. Also, when the custom dependency body object becomes a proxy because its application code is not available, the parent dependency method just performs its default implementation.

Custom dependency body classes derived from the AssocDependencyBody class implement their behavior by overriding the appropriate xxxxxxOverride() methods. Only the evaluateOverride() method must always be overridden in the custom classes. If not overridden, the other xxxxxxOverride() methods will do nothing and the default implementation in the parent AssocDependency object will be performed. This may be the appropriate behavior in most cases.

Because each AssocDependencyBody object is owned by its parent AssocDependency object, erasing the parent AssocDependency object also erases the owned AssocDependencyBody object. There is no need to erase AssocDependencyBody objects explicitly.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.AssocDependencyBody
        Autodesk.AutoCAD.DatabaseServices.AssocDimDependencyBodyBase
```

### Visual Basic

```
Public abstract Class AssocDependencyBody
Inherits DBObject
```

### C#

```
public abstract class AssocDependencyBody : DBObject;
```

### Links

[AssocDependencyBody Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_AssocDependencyBody.html), [AssocDependencyBody Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_AssocDependencyBody.html)
