### Description

This is namespace Autodesk.AutoCAD.LayerManager.

### Dynamic-Link Library (DLL)

AcDbMgd.dll

### Classes

| Class | Description |
| --- | --- |
| [AndExpression](AndExpression.md) | This .NET class wraps the `AcLyAndExpr` ObjectARX class. `AndExpr` represents a term of the form `a AND b AND c... more` |
| [LayerCollection](LayerCollection.md) | This .NET class wraps the AcArray<AcDbObjectId> ObjectARX class.`ObjectId` object is a container for the address of a database-resident object's... [more](LayerCollection.md) |
| [LayerFilter](LayerFilter.md) | This .NET class wraps the `AcLyLayerFilter` ObjectARX class.`LayerFilte`r allows the client to specify and retrieve the filter expression... [more](LayerFilter.md) |
| [LayerFilterCollection](LayerFilterCollection.md) | This .NET class wraps the `AcArray<AcLyLayerFilter*>` ObjectARX class. It represents a collection of `LayerFilter` objects. |
| [LayerGroup](LayerGroup.md) | This .NET class wraps the `AcLyLayerGroup` ObjectARX class.`LayerGroup` is derived from `LayerFilter` and serves as the access to layer... [more](LayerGroup.md) |
| [RelationalExpression](RelationalExpression.md) | This .NET class wraps the `AcLyRelExpr` ObjectARX class.`RelExpr` represents a relational expression of the form `variable``<op> constant`,... [more](RelationalExpression.md) |

### Structures

| Structure | Description |
| --- | --- |
| [LayerFilterDisplayImages](LayerFilterDisplayImages.md) | This class encapsulates the information returned by the `AcLyLayerFilter.getImages()` ObjectARX function.Implement this function to supply images to be displayed... [more](LayerFilterDisplayImages.md) |
| [LayerFilterTree](LayerFilterTree.md) | This class encapsulates the root and current `LayerFilter` objects. |
