### Description

This wraps the ObjectARX [AcDbAssocPersSubentIdPE](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocPersSubentIdPE) class.

This is a AcRx protocol extension base class that defines protocol to obtain a persistent query and manipulation protocol that is not available in the Entity class proper so that the client code can manipulate subentities of entities.

The derived concrete classes implement this protocol for the individual derived Entity classes. Only the methods that are pertinent to the particular Entity type need to be overridden.

Notice that ObjectARX provides an implementation of the AssocPersSubentityIdPE protocol extension for the common entity types such as Line, Circle, Arc, Polyline, Polyline2d, etc.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.AssocPersSubentityIdPE
```

### Visual Basic

```
Public Class AssocPersSubentityIdPE
Inherits RXObject
```

### C#

```
public class AssocPersSubentityIdPE : RXObject;
```

### Links

[AssocPersSubentityIdPE Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_AssocPersSubentityIdPE.html)
