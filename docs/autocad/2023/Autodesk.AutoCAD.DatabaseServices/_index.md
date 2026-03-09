### Description

This is namespace Autodesk.AutoCAD.DatabaseServices.

### Dynamic-Link Library (DLL)

AcDbMgd.dll

### Classes

| Class | Description |
| --- | --- |
| [AbstractViewTable](AbstractViewTable.md) | This .NET class wraps the `AcDbAbstractViewTable` ObjectARX class.`AbstractViewTable` is the base class for the two symbol table classes, `ViewTable... more` |
| [AbstractViewTableRecord](AbstractViewTableRecord.md) | This .NET class wraps the AcDbAbstractViewTableRecord ObjectARX class.`AbstractViewTableRecord` is the base class for the `ViewTableRecord` and `ViewportTableRecord` classes. |
| [ActionsToEvaluateCallback](ActionsToEvaluateCallback.md) | AcDbActionsToEvaluateCallback Wrapper This callback is used by AssocAction::getDependentActionsToEvaluate() method to inform about other actions, dependencies or arbitrary objects that should... [more](ActionsToEvaluateCallback.md) |
| [AlignedDimension](AlignedDimension.md) | This .NET class wraps the `AcDbAlignedDimension` ObjectARX class.The `AlignedDimension` class is used to represent the dimension type that dimensions... [more](AlignedDimension.md) |
| [AngularConstraint](AngularConstraint.md) | This class represents an angle constraint node in the owning Assoc2dConstraintGroup. It can be applied between two constrained lines. |
| [AnnotationScale](AnnotationScale.md) | This .NET class wraps the `AcDbAnnotationScale` ObjectARX class.That class represents a single annotation scale defined in a drawing in... [more](AnnotationScale.md) |
| [Arc](Arc.md) | This .NET class wraps the `AcDbArc` ObjectARX class.The `Arc` class represents the arc entity within AutoCAD. |
| [ArcDimension](ArcDimension.md) | This .NET class wraps the `AcDbArcDimension` ObjectARX class.That class represents an arc length dimension. |
| [Assoc2dConstraintCallback](Assoc2dConstraintCallback.md) | Client code can register callbacks derived from Assoc2dConstraintCallback that are then called when some events happen with Assoc2dConstraintGroup. |
| [Assoc2dConstraintGroup](Assoc2dConstraintGroup.md) | The Assoc2dConstraintGroup class represents a set of geometric constraint relations between subentities of geometric entities. All the geometries must lie... [more](Assoc2dConstraintGroup.md) |
| [AssocAction](AssocAction.md) | Any object that wants to exhibit associative behavior, i.e. be automatically evaluated by the associative mechanism when objects it depends... [more](AssocAction.md) |
| [AssocActionBody](AssocActionBody.md) | Abstract base class for deriving custom action body classes that implement functionality of custom actions.An object of a class... [more](AssocActionBody.md) |
| [AssocActionParam](AssocActionParam.md) | Abstract base class for all derived AcDbAssocXxxActionParam classes. Action parameters are owned by AcDbAssocParamBasedActionBody, either directly or via an AcDbAssocCompoundActionParam... [more](AssocActionParam.md) |
| [AssocArray](AssocArray.md) | AssocArray wraps the ObjectARX class [AcDbAssocArrayActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocArrayActionBody). It has the object Id of the ID of an associative array (rectangular, polar... [more](AssocArray.md) |
| [AssocArrayCommonParameters](AssocArrayCommonParameters.md) | AssocArrayCommonParameters wraps the ObjectARX [AcDbAssocArrayCommonParameters](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocArrayCommonParameters) class.This class provides an interface for manipulating array parameters that are common to Rectangular, Path... [more](AssocArrayCommonParameters.md) |
| [AssocArrayParameters](AssocArrayParameters.md) | AssocArrayParameters wraps the ObjectARX [AcDbAssocArrayParameters](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocArrayParameters) class.This class provides an interface for manipulating array parameters. Its derived classes implement logic for... [more](AssocArrayParameters.md) |
| [AssocArrayPathParameters](AssocArrayPathParameters.md) | AssocArrayPathParameters wraps the ObjectARX [AcDbAssocArrayPathParameters](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocArrayPathParameters) class.This class provides and interface for manipulating path array parameters. |
| [AssocArrayPolarParameters](AssocArrayPolarParameters.md) | AssocArrayPolarParameters wraps the ObjectARX [AcDbAssocArrayPolarParameters](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocArrayPolarParameters) class.This class provides an interface for manipulating polar array parameters. |
| [AssocArrayRectangularParameters](AssocArrayRectangularParameters.md) | AssocArrayRectangularParameters wraps the ObjectARX [AcDbAssocArrayRectangularParameters](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocArrayRectangularParameters) class.This class provides an interface for manipulating rectangular array parameters. |
| [AssocAsmBodyActionParam](AssocAsmBodyActionParam.md) | This is class Autodesk.AutoCAD.DatabaseServices.AssocAsmBodyActionParam. |
| [AssocBlendSurfaceActionBody](AssocBlendSurfaceActionBody.md) | This is class Autodesk.AutoCAD.DatabaseServices.AssocBlendSurfaceActionBody. |
| [AssocCompoundActionParam](AssocCompoundActionParam.md) | This is class Autodesk.AutoCAD.DatabaseServices.AssocCompoundActionParam. |
| [AssocDependency](AssocDependency.md) | AssocDependencies represent information about which AssocActions depend on or modify which DBObjects. This is how the associativity in the drawing... [more](AssocDependency.md) |
| [AssocDependencyBody](AssocDependencyBody.md) | Abstract base class for deriving custom dependency body classes that implement functionality of custom dependencies.An object of a class... [more](AssocDependencyBody.md) |
| [AssocDependencyPE](AssocDependencyPE.md) | Wrapper AcRx protocol extension base class that allows objects and entities to control whether they allow AssocDependencies to be attached... [more](AssocDependencyPE.md) |
| [AssocDimDependencyBody](AssocDimDependencyBody.md) | Wrapper AssocDimDependencyBody manages a Dimension entity that serves as the graphical representation of a dimensional constraint. It inherits common functionality... [more](AssocDimDependencyBody.md) |
| [AssocDimDependencyBodyBase](AssocDimDependencyBodyBase.md) | AssocDimDependencyBodyBase ties together the following objects that define a dimensional constraint:AssocVariable Keeps dimensional constraint name and expression. Assoc2dConstraintGroup Keeps... [more](AssocDimDependencyBodyBase.md) |
| [AssocEdgeActionParam](AssocEdgeActionParam.md) | This wraps the ObjectARX [AcDbAssocEdgeActionParam](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocEdgeActionParam) class. |
| [AssocEdgeChamferActionBody](AssocEdgeChamferActionBody.md) | This wraps the ObjectARX [AcDbAssocEdgeChamferActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocEdgeChamferActionBody) class. |
| [AssocEdgeFilletActionBody](AssocEdgeFilletActionBody.md) | This wraps the ObjectARX [AcDbAssocEdgeFilletActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocEdgeFilletActionBody) class. |
| [AssocEvaluationCallback](AssocEvaluationCallback.md) | This wraps the ObjectARX AcDbAssocEvaluationCallback class.A mechanism for AssocActions to notify about the progress of evaluation, to report success... [more](AssocEvaluationCallback.md) |
| [AssocExtendSurfaceActionBody](AssocExtendSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocExtendSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocExtendSurfaceActionBody) class. |
| [AssocExtrudedSurfaceActionBody](AssocExtrudedSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocExtrudedSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocExtrudedSurfaceActionBody) class. |
| [AssocFaceActionParam](AssocFaceActionParam.md) | This wraps the ObjectARX [AcDbAssocFaceActionParam](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocFaceActionParam) class. |
| [AssocFilletSurfaceActionBody](AssocFilletSurfaceActionBody.md) | This wraps the ObjectARX AcDbAssocFilletSurfaceActionBody class. |
| [AssocGeomDependency](AssocGeomDependency.md) | This class represents a dependency on a subentity (face/edge/vertex) of a geometric entity. It keeps an AssocPersSubentId that persistently identitfies... [more](AssocGeomDependency.md) |
| [AssocGlobalUtility](AssocGlobalUtility.md) | A Utility class to wrap all global utility methods |
| [AssocLoftedSurfaceActionBody](AssocLoftedSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocLoftedSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocLoftedSurfaceActionBody) class. |
| [AssocManager](AssocManager.md) | This wraps the ObjectARX [AcDbAssocManager](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocManager) class.This class currently just contains static methods to evaluate the top-level network of a given... [more](AssocManager.md) |
| [AssocNetwork](AssocNetwork.md) | The AssocNetwork class keeps a network of AssocActions. Notice that it is derived from AssocAction, therefore it also behaves as... [more](AssocNetwork.md) |
| [AssocNetworkSurfaceActionBody](AssocNetworkSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocNetworkSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocNetworkSurfaceActionBody) class. |
| [AssocObjectTransaction](AssocObjectTransaction.md) | This wraps the ObjectARX [AcDbAssocObjectPointer](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocObjectPointer) template. |
| [AssocOffsetSurfaceActionBody](AssocOffsetSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocOffsetSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocOffsetSurfaceActionBody) class. |
| [AssocParamBasedActionBody](AssocParamBasedActionBody.md) | This wraps the ObjectARX [AcDbAssocParamBasedActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocParamBasedActionBody) class. |
| [AssocPatchSurfaceActionBody](AssocPatchSurfaceActionBody.md) | This wraps [AcDbAssocPatchSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocPatchSurfaceActionBody) class. |
| [AssocPathActionParam](AssocPathActionParam.md) | This wraps the ObjectARX [AcDbAssocPathActionParam](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocPathActionParam) class. |
| [AssocPathBasedSurfaceActionBody](AssocPathBasedSurfaceActionBody.md) | This wraps [AcDbAssocPathBasedSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocPathBasedSurfaceActionBody) class. |
| [AssocPersSubentityId](AssocPersSubentityId.md) | Abstract base class used to persistently identify an SubentityId of an Entity. Unlike SubentityId that is transient and may change... [more](AssocPersSubentityId.md) |
| [AssocPersSubentityIdPE](AssocPersSubentityIdPE.md) | This wraps the ObjectARX [AcDbAssocPersSubentIdPE](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocPersSubentIdPE) class.This is a AcRx protocol extension base class that defines protocol to obtain a persistent... [more](AssocPersSubentityIdPE.md) |
| [AssocPlaneSurfaceActionBody](AssocPlaneSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocPlaneSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocPlaneSurfaceActionBody) class. |
| [AssocRevolvedSurfaceActionBody](AssocRevolvedSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocRevolvedSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocRevolvedSurfaceActionBody) class. |
| [AssocSimplePersSubentId](AssocSimplePersSubentId.md) | The concrete derived AssocPersSubentityId class that simply keeps the SubentityId when it is persistent and does not change. |
| [AssocSingleEdgePersSubentId](AssocSingleEdgePersSubentId.md) | The concrete derived AssocPersSubentId class that identifies an edge subentity if the entity has only a single edge subentity (such... [more](AssocSingleEdgePersSubentId.md) |
| [AssocSurfaceActionBody](AssocSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocSurfaceActionBody) class. |
| [AssocSweptSurfaceActionBody](AssocSweptSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocSweptSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocSweptSurfaceActionBody) class. |
| [AssocTrimSurfaceActionBody](AssocTrimSurfaceActionBody.md) | This wraps the ObjectARX [AcDbAssocTrimSurfaceActionBody](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocTrimSurfaceActionBody) class. |
| [AssocValueDependency](AssocValueDependency.md) | A concrete dependency class that represents a dependency on a scalar value, such as on a numerical variable. The dependent-on... [more](AssocValueDependency.md) |
| [AssocValueProviderPE](AssocValueProviderPE.md) | AcRx protocol extension pure virtual base class that defines protocol to get and set arbitrary simple scalar values of DBObjects.... [more](AssocValueProviderPE.md) |
| [AssocVariable](AssocVariable.md) | AssocVariable keeps a name, value and expression. The name is an arbitrary non-empty string but the client code sets rules... [more](AssocVariable.md) |
| [AssocVariableCallback](AssocVariableCallback.md) | This wraps the ObjectARX [AcDbAssocVariableCallback](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocVariableCallback) class.Client code can register callback(s) derived from AssocVariableCallback that are then called when some events... [more](AssocVariableCallback.md) |
| [AssocVertexActionParam](AssocVertexActionParam.md) | This wraps the ObjectARX [AcDbAssocVertexActionParam](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbAssocVertexActionParam) class. |
| [AttributeCollection](AttributeCollection.md) | This collection class provides a container for block reference attributes. |
| [AttributeDefinition](AttributeDefinition.md) | This .NET class wraps the `AcDbAttributeDefinition` ObjectARX class.The `AttributeDefinition` class represents the ATTDEF entity within AutoCAD. ATTDEF entities are... [more](AttributeDefinition.md) |
| [AttributeReference](AttributeReference.md) | This .NET class wraps the `AcDbAttribute` ObjectARX class.The `Attribute` class represents the ATTRIB entity within AutoCAD. ATTRIB entities are... [more](AttributeReference.md) |
| [AuditInfo](AuditInfo.md) | This .NET class wraps the `AcDbAuditInfo` ObjectARX class.This class tracks the basic audit information during a database Audit operation.... [more](AuditInfo.md) |
| [AutoConstrainEvaluationCallback](AutoConstrainEvaluationCallback.md) | Client needs to implement this callback to provide constraint priorities and priority override for autconstraint evaluation. |
| [Background](Background.md) | This .NET class wraps the `AcDbBackground` ObjectARX class.`Background` is the base class of all background objects that describe a... [more](Background.md) |
| [BeginInsertEventArgs](BeginInsertEventArgs.md) | This class provides data for the `BeginInsert` event of the database. |
| [BeginWblockBlockEventArgs](BeginWblockBlockEventArgs.md) | This class provides data for the `BeginWblockBlock` event of the database. |
| [BeginWblockEntireDatabaseEventArgs](BeginWblockEntireDatabaseEventArgs.md) | This class provides data for the `BeginWblockEntireDatabase` event of the database. |
| [BeginWblockObjectsEventArgs](BeginWblockObjectsEventArgs.md) | This class provides data for the `BeginWblockObjects` event of the database. |
| [BeginWblockSelectedObjectsEventArgs](BeginWblockSelectedObjectsEventArgs.md) | This class provides data for the `BeginWblockSelectedObjects` event of the database. |
| [BlendOptions](BlendOptions.md) | The wraps the ObjectARX [AcDbBlendOptions](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbBlendOptions) class. |
| [BlendOptionsBuilder](BlendOptionsBuilder.md) | Used to build the BlendOptions. |
| [BlockBegin](BlockBegin.md) | This .NET class wraps the `AcDbBlockBegin` ObjectARX class.The `BlockBegin` class represents the block header portion of a block definition... [more](BlockBegin.md) |
| [BlockEnd](BlockEnd.md) | This .NET class wraps the `AcDbBlockEnd` ObjectARX class.The `BlockEnd` class represents the ENDBLK object within AutoCAD. Objects of this... [more](BlockEnd.md) |
| [BlockInsertionPointsEventArgs](BlockInsertionPointsEventArgs.md) | This class provides data for the `BlockInsertionPoints` event of the database. |
| [BlockReference](BlockReference.md) | This .NET class wraps the `AcDbBlockReference` ObjectARX class.The `BlockReference` class represents the INSERT entity within AutoCAD. A block reference... [more](BlockReference.md) |
| [BlockTable](BlockTable.md) | This .NET class wraps the `AcDbBlockTable` ObjectARX class, which is the symbol table for `BlockTableRecord`s, which represent block definitions... [more](BlockTable.md) |
| [BlockTableRecord](BlockTableRecord.md) | This .NET class wraps the `AcDbBlockTableRecord` ObjectARX class.Objects of the `BlockTableRecord` class are used as containers for entities within... [more](BlockTableRecord.md) |
| [BlockTableRecordEnumerator](BlockTableRecordEnumerator.md) | This .NET class wraps the `AcDbBlockTableRecordIterator` ObjectARX class.That iterator is used to iterate through an `BlockTableRecord`. |
| [Body](Body.md) | This .NET class wraps the `AcDbBody` ObjectARX class.The `Body` class is used to represent non-manifold solids and other `ShapeManager... more` |
| [BulgeVertex](BulgeVertex.md) | This class contains a bulge value and the 2D coordinates of the associated vertex. |
| [BulgeVertexCollection](BulgeVertexCollection.md) | This collection provides a container for Autodesk.AutoCAD.DatabaseServices.BulgeVertex objects. |
| [CallerMustCloseAttribute](CallerMustCloseAttribute.md) | This is class Autodesk.AutoCAD.DatabaseServices.CallerMustCloseAttribute. |
| [Cell](Cell.md) | This class represents table cells. |
| [CellRange](CellRange.md) | This class represents ranges of table cells.Autodesk.AutoCAD.DatabaseServices.CellRange.CellRange Default constructor. |
| [CenterPointConstraint](CenterPointConstraint.md) | This class represents a Concentric constraint node in the owning Assoc2dConstraintGroup. It can be applied between a point and a... [more](CenterPointConstraint.md) |
| [Circle](Circle.md) | This .NET class wraps the `AcDbCircle` ObjectARX class. The `Circle` class represents the circle entity within AutoCAD. |
| [ColinearConstraint](ColinearConstraint.md) | This class represents a Colinear (coincident) constraint node in the owning Assoc2dConstraintGroup. It can be applied between two constrained line.... [more](ColinearConstraint.md) |
| [CompositeConstraint](CompositeConstraint.md) | This class represents a composite constraint node in the owning Assoc2dConstraintGroup. It is the base class for all the kind... [more](CompositeConstraint.md) |
| [CompoundObjectId](CompoundObjectId.md) | Class used to identify an Object in an Database when the object is references via a path of BlockReferences, and... [more](CompoundObjectId.md) |
| [ConcentricConstraint](ConcentricConstraint.md) | This class represents a Concentric constraint node in the owning Assoc2dConstraintGroup. It can be applied between two circles, arcs or... [more](ConcentricConstraint.md) |
| [Constrained2PointsConstructionLine](Constrained2PointsConstructionLine.md) | This class represents a constrained unbounded construction line node in the owning Assoc2dConstraintGroup. Internally it is made coincident to two... [more](Constrained2PointsConstructionLine.md) |
| [ConstrainedArc](ConstrainedArc.md) | This class represents a constrained arc node in the owning Assoc2dConstraintGroup. |
| [ConstrainedBoundedEllipse](ConstrainedBoundedEllipse.md) | This class represents a constrained ellipse arc node in the owning Assoc2dConstraintGroup. |
| [ConstrainedBoundedLine](ConstrainedBoundedLine.md) | This class represents a constrained bounded line node in the owning Assoc2dConstraintGroup. |
| [ConstrainedCircle](ConstrainedCircle.md) | This class represents a constrained circle node in the owning Assoc2dConstraintGroup. |
| [ConstrainedConstructionLine](ConstrainedConstructionLine.md) | This class represents a constrained unbounded construction line node in the owning Assoc2dConstraintGroup.It does not take any initial value... [more](ConstrainedConstructionLine.md) |
| [ConstrainedCurve](ConstrainedCurve.md) | This class represents a constrained curve node in the owning Assoc2dConstraintGroup. |
| [ConstrainedDatumLine](ConstrainedDatumLine.md) | This class represents a constrained datum unbounded line node in the owning Assoc2dConstraintGroup.It is read-only and for reference as... [more](ConstrainedDatumLine.md) |
| [ConstrainedEllipse](ConstrainedEllipse.md) | This class represents a constrained ellipse node in the owning Assoc2dConstraintGroup. |
| [ConstrainedGeometry](ConstrainedGeometry.md) | This class represents a constrained geometry node in the owning Assoc2dConstraintGroup.It is the base class for all the kind... [more](ConstrainedGeometry.md) |
| [ConstrainedImplicitPoint](ConstrainedImplicitPoint.md) | This class represents a constrained implicit point node in the owning Assoc2dConstraintGroup.A constrained implicit point is always associated with... [more](ConstrainedImplicitPoint.md) |
| [ConstrainedLine](ConstrainedLine.md) | This class represents a constrained unbounded line node in the owning Assoc2dConstraintGroup. |
| [ConstrainedPoint](ConstrainedPoint.md) | This class represents a constrained point node in the owning Assoc2dConstraintGroup.Usually It holds a reference to a AssocGeomDependency object... [more](ConstrainedPoint.md) |
| [ConstrainedRigidSet](ConstrainedRigidSet.md) | This class represents a constrained rigid set node in the owning Assoc2dConstraintGroup. |
| [ConstrainedSpline](ConstrainedSpline.md) | This class represents a constrained NURBS spline node in the owning Assoc2dConstraintGroup. |
| [ConstraintGroupNode](ConstraintGroupNode.md) | This class represents a node owned by Assoc2dConstraintGroup. Usually a node is connected with multiple other nodes and the connection... [more](ConstraintGroupNode.md) |
| [Curve](Curve.md) | This .NET class wraps the `AcDbCurve` ObjectARX class.The `Curve` class is the base class for all the entity classes... [more](Curve.md) |
| [CustomObjectSnapMode](CustomObjectSnapMode.md) | This .NET class wraps the `AcDbCustomOsnapMode` and `AcDbCustomOsnapManager` ObjectARX classes.Whenever a keyword representing a built-in OSNAP mode can be... [more](CustomObjectSnapMode.md) |
| [DataAdapterProvider](DataAdapterProvider.md) | This .NET class wraps the `AcDbDataAdapterProvider` ObjectARX class. |
| [Database](Database.md) | This .NET class wraps the `AcDbDatabase` ObjectARX class.The `Database` class represents the AutoCAD drawing file. Each `Database` object contains... [more](Database.md) |
| [DatabaseIOEventArgs](DatabaseIOEventArgs.md) | This class provides data for the `DwgFileOpened`, `BeginSave` and `SaveComplete` events of the database. |
| [DatabaseSummaryInfoBuilder](DatabaseSummaryInfoBuilder.md) | This class is required to build instances of `Autodesk.AutoCAD.DatabaseServices.DatabaseSummaryInfo`, which is an immutable value type. |
| [DataCell](DataCell.md) | This .NET class wraps the `AcDbDataCell` ObjectARX class.The `DataCell` class provides a way to represent the following data types... [more](DataCell.md) |
| [DataCellCollection](DataCellCollection.md) | This .NET class is a wrapper for the typedef `AcArray<AcDbDataCell>` ObjectARX class.An `DataCellArray` is used as an argument to... [more](DataCellCollection.md) |
| [DataColumn](DataColumn.md) | This .NET class wraps the `AcDbDataColumn` ObjectARX class. It represents a single column of a `DataTable`. |
| [DataLink](DataLink.md) | This .NET class wraps the `AcDbDataLink` ObjectARX class.It manages the connection information for establishing a data link between a... [more](DataLink.md) |
| [DataLinkManager](DataLinkManager.md) | This .NET class wraps the `AcDbDataLinkManager` ObjectARX class.This class is used to manage the data links in a database.... [more](DataLinkManager.md) |
| [DataTable](DataTable.md) | This .NET class wraps the `AcDbDataTable` ObjectARX class.The `DataTable` class provides a general-purpose repository for simple numeric, character, 3D... [more](DataTable.md) |
| [DBDictionary](DBDictionary.md) | This .NET class wraps the `AcDbDictionary` ObjectARX class.`DBDictionary` is a database-resident object dictionary, which maintains a map between text... [more](DBDictionary.md) |
| [DbDictionaryEnumerator](DbDictionaryEnumerator.md) | This .NET class wraps the `AcDbDictionaryIterator` ObjectARX class.It provides the ability to iterate through an `Dictionary`. |
| [DbHomeView](DbHomeView.md) | This .NET class wraps the `AcDbHomeView` ObjectARX class.This class objectifies the navigation home view. |
| [DBObject](DBObject.md) | This .NET class wraps the `AcDbObject` ObjectARX class.The `DBObject` class is the base class for all objects that reside... [more](DBObject.md) |
| [DBObjectCollection](DBObjectCollection.md) | An interface to a collection of `DBObject`s. |
| [DBObjectReferenceCollection](DBObjectReferenceCollection.md) | This class provides a container for `Autodesk.AutoCAD.DatabaseServices.DBObjectReference` objects. |
| [DBPoint](DBPoint.md) | This .NET class wraps the `AcDbPoint` ObjectARX class.It represents the point entity within AutoCAD. A point entity has a... [more](DBPoint.md) |
| [DBText](DBText.md) | This .NET class wraps the `AcDbText` ObjectARX class.It is the representation for the TEXT entity within AutoCAD. |
| [DBVisualStyle](DBVisualStyle.md) | This is a .NET wrapper for the `AcDbVisualStyle` ObjectARX class.This class describes the visual style database object, which contains... [more](DBVisualStyle.md) |
| [DetailSymbol](DetailSymbol.md) | The DetailSymbol class represents the detail view symbol entity used by model documentation views in association with a Viewport entity.... [more](DetailSymbol.md) |
| [DetailViewStyle](DetailViewStyle.md) | The wrapper class for the AcDbDetailViewStyle class. |
| [DgnDefinition](DgnDefinition.md) | This .NET class wraps the `AcDbDgnDefinition` ObjectARX class.Represents DGN underlays in the drawing. Underlays are similar to raster images... [more](DgnDefinition.md) |
| [DgnReference](DgnReference.md) | This .NET class wraps the `AcDbDgnReference` ObjectARX class.Represents DGN underlays in the drawing. Underlays are similar to raster images... [more](DgnReference.md) |
| [DgnUnderlayItem](DgnUnderlayItem.md) | This .NET class wraps the `AcDbDgnUnderlayItem` ObjectARX class. It represents underlay items. |
| [DiametricDimension](DiametricDimension.md) | This .NET class wraps the `AcDbDiametricDimension` ObjectARX class. It represents the diameter dimension type in AutoCAD.This dimension type requires... [more](DiametricDimension.md) |
| [DictionaryWithDefaultDictionary](DictionaryWithDefaultDictionary.md) | This .NET class wraps the `AcDbDictionaryWithDefault` ObjectARX class.This class enhances the `Dictionary` class by adding the concept of a... [more](DictionaryWithDefaultDictionary.md) |
| [Dimension](Dimension.md) | This .NET class wraps the `AcDbDimension` ObjectARX class.The `Dimension` class is the base class for the classes that represent... [more](Dimension.md) |
| [DimensionStyleOverrule](DimensionStyleOverrule.md) | This .NET class wraps ObjectARX class AcDbDimensionStyleOverrule. it overrules a subset of dimension style related operations that Dimension (AcDbDimension) class... [more](DimensionStyleOverrule.md) |
| [DimStyleTable](DimStyleTable.md) | This .NET class wraps the `AcDbDimStyleTable` ObjectARX class.It is the symbol table for `DimStyleTableRecord`s, which represents dimension styles... [more](DimStyleTable.md) |
| [DimStyleTableRecord](DimStyleTableRecord.md) | This .NET class wraps the `AcDbDimStyleTableRecord` ObjectARX class.Objects of this class represent the records found in the `DimStyleTable`.... [more](DimStyleTableRecord.md) |
| [DistanceConstraint](DistanceConstraint.md) | This class represents a distance constraint node in the owning Assoc2dConstraintGroup. It can be applied between two constrained geometries (normally... [more](DistanceConstraint.md) |
| [DrawOrderTable](DrawOrderTable.md) | This .NET class wraps the `AcDbSortentsTable` ObjectARX class.`DrawOrderTable` is the persistent container for draw order information. It resides in... [more](DrawOrderTable.md) |
| [DwfDefinition](DwfDefinition.md) | This .NET class wraps the `AcDbDwfDefinition` ObjectARX class.Represents DWF underlays in the drawing. Underlays are similar to raster images... [more](DwfDefinition.md) |
| [DwfReference](DwfReference.md) | This .NET class wraps the `AcDbDwfReference` ObjectARX class.Represents DWF underlays in the drawing. Underlays are similar to raster images... [more](DwfReference.md) |
| [DwgFiler](DwgFiler.md) | This abstract class provides the interface for derived classes that are used for I/O operations that work with the DWG... [more](DwgFiler.md) |
| [DxfFiler](DxfFiler.md) | This .NET class wraps the `AcDbDxfFiler` ObjectARX class.This abstract class provides the interface for derived classes that are used... [more](DxfFiler.md) |
| [DynamicBlockReferenceProperty](DynamicBlockReferenceProperty.md) | This .NET class wraps the `AcDbDynBlockReferenceProperty` ObjectARX class.This class encapsulates a property on a dynamic block reference, and provides... [more](DynamicBlockReferenceProperty.md) |
| [DynamicBlockReferencePropertyCollection](DynamicBlockReferencePropertyCollection.md) | This class provides a container for `Autodesk.AutoCAD.DatabaseServices.DynamicBlockReferenceProperty` objects. |
| [DynamicBlockReferencePropertyCollectionEnumerator](DynamicBlockReferencePropertyCollectionEnumerator.md) | This class enumerates the properties in a `DynamicBlockReferencePropertyCollection`. |
| [DynamicDimensionChangedEventArgs](DynamicDimensionChangedEventArgs.md) | This class provides data for the `OnDimensionValueChanged` function of the `Jig` class. |
| [DynamicDimensionData](DynamicDimensionData.md) | This .NET class wraps the `AcDbDimData` ObjectARX class.The `DynamicDimensionData` class supports dynamic dimensions for objects derived from `Entity`.... [more](DynamicDimensionData.md) |
| [DynamicDimensionDataCollection](DynamicDimensionDataCollection.md) | This class represents a collection of `DynamicDimenionData` objects. |
| [EdgeRef](EdgeRef.md) | This wraps the ObjectARX [AcDbEdgeRef](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbEdgeRef) class. |
| [Ellipse](Ellipse.md) | This .NET class wraps the `AcDbEllipse` ObjectARX class.It represents the ELLIPSE entity in AutoCAD. It contains the methods to... [more](Ellipse.md) |
| [Entity](Entity.md) | This .NET class wraps the `AcDbEntity` ObjectARX class. It is the base class for all database objects having a graphical... [more](Entity.md) |
| [EntityAlignmentEventArgs](EntityAlignmentEventArgs.md) | This class provides data for the `EntityAlignment` event. |
| [EqualCurvatureConstraint](EqualCurvatureConstraint.md) | This class represents a EqualCurvature constraint node in the owning Assoc2dConstraintGroup.It can be applied between a bounded spline and... [more](EqualCurvatureConstraint.md) |
| [EqualDistanceConstraint](EqualDistanceConstraint.md) | This class represents a EqualDistance constraint node in the owning Assoc2dConstraintGroup.It can be applied between two pairs of points.... [more](EqualDistanceConstraint.md) |
| [EqualHelpParameterConstraint](EqualHelpParameterConstraint.md) | This class represents a EqualHelpParameter constraint node in the owning Assoc2dConstraintGroup.It can be applied between two [HelpParameter](HelpParameter.md) objects which... [more](EqualHelpParameterConstraint.md) |
| [EqualLengthConstraint](EqualLengthConstraint.md) | This class represents a EqualLength constraint node in the owning Assoc2dConstraintGroup.It can be applied between two constrained bounded lines... [more](EqualLengthConstraint.md) |
| [EqualRadiusConstraint](EqualRadiusConstraint.md) | This class represents a EqualRadius constraint node in the owning Assoc2dConstraintGroup.It can be applied between two constrained circles (arcs).... [more](EqualRadiusConstraint.md) |
| [ExplicitConstraint](ExplicitConstraint.md) | This class represents a dimensional constraint node in the owning Assoc2dConstraintGroup.It is the base class for all the kind... [more](ExplicitConstraint.md) |
| [ExtrudedSurface](ExtrudedSurface.md) | This class represents an extruded surface entity. It provides methods to create and manipulate ASM surfaces. |
| [Face](Face.md) | This .NET class wraps the `AcDbFace` ObjectARX class.It represents the `3dface` entity within AutoCAD. |
| [FaceRecord](FaceRecord.md) | This .NET class wraps the `AcDbFaceRecord` ObjectARX class.The `FaceRecord` class is a special class of vertex that is used... [more](FaceRecord.md) |
| [FaceRef](FaceRef.md) | This wraps the ObjectARX [AcDbFaceRef](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbFaceRef) class. |
| [FeatureControlFrame](FeatureControlFrame.md) | This .NET class wraps the `AcDbFcf` ObjectARX class.Feature Control Frames for Geometric Dimensioning and Tolerancing are the entity type... [more](FeatureControlFrame.md) |
| [Field](Field.md) | This .NET class wraps the `AcDbField` ObjectARX class.It represents a field. The field can evaluate to one of the... [more](Field.md) |
| [FieldCodeWithChildren](FieldCodeWithChildren.md) | This class contains a field code plus its embedded or nested (child) fields. See the `Field.getFieldCode()` function in the ObjectARX... [more](FieldCodeWithChildren.md) |
| [FixedConstraint](FixedConstraint.md) | This class represents a Fixed constraint node in the owning Assoc2dConstraintGroup.It can be applied on any constrained geometry. |
| [FormattedTableData](FormattedTableData.md) | This .NET class wraps the `AcDbFormattedTableData` ObjectARX class.This class derives from `LinkedTableData` and adds formatting support for the cells,... [more](FormattedTableData.md) |
| [G2SmoothConstraint](G2SmoothConstraint.md) | This class represents a G2Smooth composite constraint node in the owning Assoc2dConstraintGroup.It can be applied between a constrained bounded... [more](G2SmoothConstraint.md) |
| [GeoCoordinateCategory](GeoCoordinateCategory.md) | This is class Autodesk.AutoCAD.DatabaseServices.GeoCoordinateCategory. |
| [GeoCoordinateSystem](GeoCoordinateSystem.md) | The GeoCoordinate class represents a coordinate reference system (CRS) definition. A CRS is also being referred to as a spatial... [more](GeoCoordinateSystem.md) |
| [GeoCoordinateTransformer](GeoCoordinateTransformer.md) | This is class Autodesk.AutoCAD.DatabaseServices.GeoCoordinateTransformer. |
| [GeoLocationData](GeoLocationData.md) | This .NET class wraps the `AcDbGeoData` ObjectARX class.This class maintains geo-location data, including `DwgPoint`, `UpDirection`, `NorthDirection` in... [more](GeoLocationData.md) |
| [GeomapImage](GeomapImage.md) | The GeomapImage class represents an embedded raster image which is captured from a portion of LiveMap. |
| [GeometricalConstraint](GeometricalConstraint.md) | This class represents a constraint node in the owning Assoc2dConstraintGroup.It is the base class for all kinds of constraints,... [more](GeometricalConstraint.md) |
| [GeometryOverrule](GeometryOverrule.md) | This .NET class wraps the ObjectARX class [AcDbGeometryOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbGeometryOverrule). |
| [GeomRef](GeomRef.md) | This wraps the ObjectARX [AcDbGeomRef](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbGeomRef) class |
| [GeoPositionMarker](GeoPositionMarker.md) | The GeoPositionMarker class represents a Geographical location aware marker object with label. |
| [GradientBackground](GradientBackground.md) | This .NET class wraps the `AcDbGradientBackground` ObjectARX class. This class represents a gradient background. |
| [Graph](Graph.md) | This .NET class wraps the `AcDbGraph` ObjectARX class.This class provides a generic graph container implementation. One other class is... [more](Graph.md) |
| [GraphNode](GraphNode.md) | This .NET class wraps the `AcDbGraphNode` ObjectARX class.This class provides a generic graph node implementation. One other class is... [more](GraphNode.md) |
| [GraphNodeCollection](GraphNodeCollection.md) | This class contains a collection of graph nodes. |
| [GripData](GripData.md) | This .NET class wraps the ObjectARX class GripData class.This class describes a specific grip for a specific entity. It... [more](GripData.md) |
| [GripMode](GripMode.md) | The type that contains all information to present a single mode. |
| [GripModeCollection](GripModeCollection.md) | The collection that wraps AcArray of AcDbMultiModesGripPE::GripMode |
| [GripOverrule](GripOverrule.md) | This .NET class wraps the ObjectARX class [AcDbGripOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbGripOverrule). |
| [GroundPlaneBackground](GroundPlaneBackground.md) | This .NET class wraps the `AcDbGroundPlaneBackground` ObjectARX class.This class represents a ground plane background. |
| [Group](Group.md) | This .NET class wraps the `AcDbGroup` ObjectARX class.The `Group` class represents a collection of entities referred to by a... [more](Group.md) |
| [Hatch](Hatch.md) | This .NET class wraps the `Hatch` ObjectARX class.`Hatch` is a planar entity that can be created and placed in... [more](Hatch.md) |
| [HatchLoop](HatchLoop.md) | This class encapsulates data for defining a hatch boundary loop. See the `Hatch.appendLoop(Adesk.Int32 loopType, const Point2dArray vertices, const AcGeDoubleArray bulges)... more` |
| [Helix](Helix.md) | This .NET class wraps the AcDbHelix ObjectARX class.This class implements the AutoCAD helix entity. `Helix` derives from `Spline`,... [more](Helix.md) |
| [HelpParameter](HelpParameter.md) | This class represents a help parameter node in the owning Assoc2dConstraintGroup.Help parameters are only applicable for splines and ellipses... [more](HelpParameter.md) |
| [HighlightOverrule](HighlightOverrule.md) | This .NET class wraps the ObjectARX class [AcDbHighlightOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbHighlightOverrule). |
| [HighlightStateOverrule](HighlightStateOverrule.md) | This wraps the ObjectARX [AcDbHighlightStateOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbHighlightStateOverrule) class. |
| [HorizontalConstraint](HorizontalConstraint.md) | This class represents a Horizontal constraint node in the owning Assoc2dConstraintGroup.It can be applied on one constrained line. |
| [HostApplicationServices](HostApplicationServices.md) | This .NET class wraps the `AcDbHostApplicationServices` ObjectARX class.The `HostApplicationServices` class provides various services to host applications at runtime. These... [more](HostApplicationServices.md) |
| [HyperLink](HyperLink.md) | This .NET class wraps the `AcDbHyperlink` ObjectARX class.A `Hyperlink` object contains the hyperlink name (for example, *http://www.autodesk.com*), a... [more](HyperLink.md) |
| [HyperLinkCollection](HyperLinkCollection.md) | This .NET class wraps the `AcDbHyperlinkCollection` ObjectARX class.This class is a collection of `Hyperlink` objects. The `HyperlinkCollection` deletes its... [more](HyperLinkCollection.md) |
| [IBLBackground](IBLBackground.md) | Image based lighting background. |
| [IdMapping](IdMapping.md) | `IdMapping` is used by the deep clone operation to map `ObjectIds` between original objects and their clones (using `IdPairs`).... [more](IdMapping.md) |
| [IdMappingEventArgs](IdMappingEventArgs.md) | This class provides data for the various events of the database. |
| [Image](Image.md) | This .NET class wraps the `AcDbImage` ObjectARX class.Abstract base class for immediate mode raster-based entities, including `RasterImage`. Every... [more](Image.md) |
| [ImageBackground](ImageBackground.md) | This .NET class wraps the `AcDbImageBackground` ObjectARX class.This class represents a background image. |
| [InterferenceProtocolExtension](InterferenceProtocolExtension.md) | This .NET class wraps the `AcDbInterferencePE` ObjectARX class.It is the protocol extension abstract base class. |
| [LayerStateManager](LayerStateManager.md) | This .NET class wraps the `AcDbLayerStateManager` ObjectARX class.The `LayerStateManager` class is used to access and manipulate individual layer states... [more](LayerStateManager.md) |
| [LayerTable](LayerTable.md) | This .NET class wraps the `AcDbLayerTable` ObjectARX class.This class is the symbol table for layers. |
| [LayerTableRecord](LayerTableRecord.md) | This .NET class wraps the `AcDbLayerTableRecord` ObjectARX class.Objects of this class represent records in the `LayerTable`. Each of... [more](LayerTableRecord.md) |
| [LayerViewportProperties](LayerViewportProperties.md) | Defines further properties of the layer viewports in `LayerTableRecord`. |
| [Layout](Layout.md) | This .NET class wraps the `AcDbLayout` ObjectARX class.An `Layout` object stores characteristics of each paperspace layout. Layout objects are... [more](Layout.md) |
| [LayoutCopiedEventArgs](LayoutCopiedEventArgs.md) | This class provides data for `LayoutCopied` event of the `LayoutManager` class. |
| [LayoutEventArgs](LayoutEventArgs.md) | This class provides data for various events of the `LayoutManager` class. |
| [LayoutManager](LayoutManager.md) | This .NET class wraps the `AcDbLayoutManager` ObjectARX class.This is an interface class for database-specific routines that manipulate and access... [more](LayoutManager.md) |
| [LayoutRenamedEventArgs](LayoutRenamedEventArgs.md) | This class provides data for `LayoutRenamed` event of the `LayoutManager` class. |
| [Leader](Leader.md) | This .NET class wraps the `AcDbLeader` ObjectARX class.The `Leader` class represents the LEADER entity within AutoCAD. Leaders are considered... [more](Leader.md) |
| [Light](Light.md) | This .NET class wraps the `AcDbLight` ObjectARX class.This is a container for all properties relating to a generic light.... [more](Light.md) |
| [Line](Line.md) | This .NET class wraps the `AcDbLine` ObjectARX class.This class represents the line entity in AutoCAD. A line object is... [more](Line.md) |
| [LineAngularDimension2](LineAngularDimension2.md) | This .NET class wraps the `AcDb2LineAngularDimension` ObjectARX class.This class represents the angular dimension defined by two lines (as opposed... [more](LineAngularDimension2.md) |
| [LinetypeTable](LinetypeTable.md) | This .NET class wraps the `AcDbLinetypeTable` ObjectARX class.This class is the symbol table for `LinetypeTableRecord`s, which represent the... [more](LinetypeTable.md) |
| [LinetypeTableRecord](LinetypeTableRecord.md) | This .NET class wraps the `AcDbLinetypeTableRecord` ObjectARX class.Objects of this class represent records in the `LinetypeTable`. Each of... [more](LinetypeTableRecord.md) |
| [LineWeightConverter](LineWeightConverter.md) | This class is used to convert lineweights. |
| [LinkedData](LinkedData.md) | This .NET class wraps the `AcDbLinkedData` ObjectARX class.This class is used to support data linking. |
| [LinkedTableData](LinkedTableData.md) | This .NET class wraps the `AcDbLinkedTableData` ObjectARX class.This class is used to store and manage data in a tabular... [more](LinkedTableData.md) |
| [LoftedSurface](LoftedSurface.md) | This .NET class wraps the `AcDbLoftedSurface` ObjectARX class.This class represents a lofted surface entity. It provides methods to create... [more](LoftedSurface.md) |
| [LoftOptions](LoftOptions.md) | This .NET class wraps the `AcDbLoftOptions` ObjectARX class.Utility class for setting options used by `LoftedSurface.CreateLoftedSurface()` . These options can... [more](LoftOptions.md) |
| [LoftOptionsBuilder](LoftOptionsBuilder.md) | This is a helper class that is used to populate a `DatabaseServices.LoftOptions` object from the loft options sysvars. |
| [LoftOptionsCheckCurvesOut](LoftOptionsCheckCurvesOut.md) | This class is a container for the Boolean values output by the `LoftOptions.checkLoftCurves()` ObjectARX function. |
| [LoftProfile](LoftProfile.md) | This wraps the ObjectARX [AcDbLoftProfile](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbLoftProfile) class. |
| [LongTransaction](LongTransaction.md) | This wraps the ObjectARX [AcDbLongTransaction](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbLongTransaction) class |
| [MatchProperties](MatchProperties.md) | This .NET class wraps the `AcDbMatchProperties` ObjectARX class. |
| [Material](Material.md) | This .NET class wraps the `AcDbMaterial` ObjectARX class.The `Material` class is used to define, store, and display material properties... [more](Material.md) |
| [MidPointConstraint](MidPointConstraint.md) | This class represents a MidPoint constraint node in the owning Assoc2dConstraintGroup.It can be applied between a point and a... [more](MidPointConstraint.md) |
| [MInsertBlock](MInsertBlock.md) | This .NET class wraps the `AcDbMInsertBlock` ObjectARX class.The `MInsertBlock` class represents a special form of the INSERT entity in... [more](MInsertBlock.md) |
| [MLeader](MLeader.md) | This .NET class wraps the `AcDbMLeader` ObjectARX class.The `MLeader` class represents the multi-leader object. |
| [MLeaderStyle](MLeaderStyle.md) | This .NET class wraps the `AcDbMLeaderStyle` ObjectARX class.This class is the main class used for the multiple leader style... [more](MLeaderStyle.md) |
| [Mline](Mline.md) | This .NET class wraps the `Mline` ObjectARX class.The `Mline` class represents the AutoCAD MLINE entity. This multi-line entity allows... [more](Mline.md) |
| [MlineStyle](MlineStyle.md) | This .NET class wraps the `AcDbMlineStyle` ObjectARX class.`MlineStyle` class objects are used to store the information about the number,... [more](MlineStyle.md) |
| [MlineStyleElementCollection](MlineStyleElementCollection.md) | This collection class provides a container for `MlineStyleElement` objects. |
| [MlineStyleElementCollectionEnumerator](MlineStyleElementCollectionEnumerator.md) | This class enumerates the contents of `MlineStyleElementCollection` objects. |
| [MText](MText.md) | This .NET class wraps the `AcDbMText` ObjectARX class.The `MText` class represents the MTEXT entity type within AutoCAD.An MTEXT... [more](MText.md) |
| [MTextFragment](MTextFragment.md) | This .NET class wraps the `AcDbMTextFragment` ObjectARX struct.This class is used to describe a fragment of text as extracted... [more](MTextFragment.md) |
| [MultiModesGripPE](MultiModesGripPE.md) | When implemented and registered as a protocol extension to an Autodesk.AutoCAD.DatabaseServices.Entity-derived class, this protocol extension interface specifies the communication with... [more](MultiModesGripPE.md) |
| [NormalConstraint](NormalConstraint.md) | This class represents a Normal constraint node in the owning Assoc2dConstraintGroup.Currently it can only be applied between a line... [more](NormalConstraint.md) |
| [Notifier](Notifier.md) | This is class Autodesk.AutoCAD.DatabaseServices.Notifier. |
| [NurbSurface](NurbSurface.md) | This wraps the ObjectARX [AcDbNurbSurface](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbNurbSurface) class. |
| [ObjectContext](ObjectContext.md) | This .NET class wraps the `AcDbObjectContext` ObjectARX class.An abstract base class for representing a particular context which may affect... [more](ObjectContext.md) |
| [ObjectContextCollection](ObjectContextCollection.md) | This .NET class wraps the `AcDbObjectContextCollection` ObjectARX class.An interface to an application-defined collection of `ObjectContext` objects.Applications implement this... [more](ObjectContextCollection.md) |
| [ObjectContextCollectionEnumerator](ObjectContextCollectionEnumerator.md) | This .NET class wraps the `AcDbObjectContextCollectionIterator` ObjectARX class.An iterator interface for `ObjectContext` objects stored in an `ObjectContextCollection`.Applications... [more](ObjectContextCollectionEnumerator.md) |
| [ObjectContextManager](ObjectContextManager.md) | This .NET class wraps the `AcDbObjectContextManager` ObjectARX class.Exposes the collection of context types supported by the drawing.Each `Database... more` |
| [ObjectErasedEventArgs](ObjectErasedEventArgs.md) | This class provides data for the ObjectErased event of the Database class. |
| [ObjectEventArgs](ObjectEventArgs.md) | This class provides data for various object-related events of the database. |
| [ObjectIdCollection](ObjectIdCollection.md) | This class contains a collection of Object IDs. |
| [ObjectIdGraph](ObjectIdGraph.md) | This .NET class wraps the `AcDbObjectIdGraph` ObjectARX class.`ObjectIdGraph` is derived from `Graph` and is used to represent the relationship... [more](ObjectIdGraph.md) |
| [ObjectIdGraphNode](ObjectIdGraphNode.md) | Wraps the ObjectARX [AcDbObjectIdGraphNode](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbObjectIdGraphNode) class. |
| [ObjectOverrule](ObjectOverrule.md) | This .NET class wraps the ObjectARX class [AcDbObjectOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbObjectOverrule). |
| [ObjectSnapContext](ObjectSnapContext.md) | This class represents the input parameters of the `CustomOsnapInfo.getOsnapInfo()` ObjectARX function. |
| [ObjectSnapInfo](ObjectSnapInfo.md) | This class represents the output parameters of `CustomOsnapInfo.getOsnapInfo()` ObjectARX function. |
| [ObjectTypeAttribute](ObjectTypeAttribute.md) | This class reports the type of an object. |
| [Ole2Frame](Ole2Frame.md) | This .NET class wraps the `AcDbOle2Frame` ObjectARX class.This class provides support for OLE 2 objects in AutoCAD drawings. Essentially... [more](Ole2Frame.md) |
| [OpenCloseTransaction](OpenCloseTransaction.md) | This class may be used instead of the transaction class in certain scenarios.. It wraps the `ObjectId.Open`/`Close` functions,... [more](OpenCloseTransaction.md) |
| [OpenModeAttribute](OpenModeAttribute.md) | Reports the open mode. See the `OpenMode` enum documentation for more information. |
| [OsnapOverrule](OsnapOverrule.md) | This .NET class wraps the ObjectARX class [AcDbOsnapOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbOsnapOverrule). |
| [ParallelConstraint](ParallelConstraint.md) | This class represents a Parallel constraint node in the owning Assoc2dConstraintGroup.It can be applied between two constrained lines. |
| [PathRef](PathRef.md) | This wraps the ObjectARX [AcDbPathRef](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbPathRef) class. |
| [PdfDefinition](PdfDefinition.md) | This .NET class wraps the ObjectARX class [AcDbPdfDefinition](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbPdfDefinition). |
| [PdfReference](PdfReference.md) | This .NET class wraps the ObjectARX class [AcDbPdfReference](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbPdfReference). |
| [PerpendicularConstraint](PerpendicularConstraint.md) | This class represents a Perpendicular constraint node in the owning Assoc2dConstraintGroup.It can be applied between two lines. |
| [PlaceHolder](PlaceHolder.md) | This .NET class wraps the `AcDbPlaceHolder` ObjectARX class.This class provides a way to instantiate what is essentially just an... [more](PlaceHolder.md) |
| [PlaneSurface](PlaneSurface.md) | This .NET class wraps the `AcDbPlaneSurface` ObjectARX class.This class represents a plane surface entity. It provides methods to create... [more](PlaneSurface.md) |
| [PlotSettings](PlotSettings.md) | This .NET class wraps the `AcDbPlotSettings` ObjectARX class.The `PlotSettings` object stores "what-to-plot" settings as a named plot setup description.... [more](PlotSettings.md) |
| [PlotSettingsValidator](PlotSettingsValidator.md) | This .NET class wraps the `AcDbPlotSettingsValidator` ObjectARX class.This class exports access methods that validate data on an `PlotSettings` object... [more](PlotSettingsValidator.md) |
| [PlotStyleTableChangedEventArgs](PlotStyleTableChangedEventArgs.md) | This class provides data for `PlotStyleTableChanged` event of the `LayoutManager` class. |
| [Point3AngularDimension](Point3AngularDimension.md) | This .NET class wraps the `AcDb3PointAngularDimension` ObjectARX class.The `Point3AngularDimension` class represents the angular dimension defined by three points (as... [more](Point3AngularDimension.md) |
| [PointCloud](PointCloud.md) | This is class Autodesk.AutoCAD.DatabaseServices.PointCloud. |
| [PointCloudClassificationColorRamp](PointCloudClassificationColorRamp.md) | This is class Autodesk.AutoCAD.DatabaseServices.PointCloudClassificationColorRamp. |
| [PointCloudColorMap](PointCloudColorMap.md) | This is class Autodesk.AutoCAD.DatabaseServices.PointCloudColorMap. |
| [PointCloudColorRamp](PointCloudColorRamp.md) | This is class Autodesk.AutoCAD.DatabaseServices.PointCloudColorRamp. |
| [PointCloudCrop](PointCloudCrop.md) | This class defines a cropping boundary for the PointCloudEx entity. Each cropping boundary contains a plane which locates the boundary,... [more](PointCloudCrop.md) |
| [PointCloudDefEx](PointCloudDefEx.md) | The `PointCloudDefEx` object (or "point cloud extension definition object") controls the actual point cloud data associated with one or more... [more](PointCloudDefEx.md) |
| [PointCloudEx](PointCloudEx.md) | The `PointCloudEx` entity (or "point cloud extension entity") works with the `AcDbPointCloudDefEx` object (or "point cloud extension definition object") to... [more](PointCloudEx.md) |
| [PointCloudItem](PointCloudItem.md) | Class point cloud item, which presents different type of point cloud elements, for example project, scan, region, etc. |
| [PointCoincidenceConstraint](PointCoincidenceConstraint.md) | This class represents a PointCoincidence (coincident) constraint node in the owning Assoc2dConstraintGroup.It can be applied between two constrained point.... [more](PointCoincidenceConstraint.md) |
| [PointCurveConstraint](PointCurveConstraint.md) | This class represents a PointCurve (coincident) constraint node in the owning Assoc2dConstraintGroup.It can be applied between a constrained point... [more](PointCurveConstraint.md) |
| [PolyFaceMesh](PolyFaceMesh.md) | This .NET class wraps the `AcDbPolyFaceMesh` ObjectARX class.The `PolyFaceMesh` class represents the `PolyFaceMesh` special polyline entity type within AutoCAD.... [more](PolyFaceMesh.md) |
| [PolyFaceMeshVertex](PolyFaceMeshVertex.md) | This .NET class wraps the `AcDbPolyFaceMeshVertex` ObjectARX class.The `PolyFaceMeshVertex` class represents the vertices within `PolyFaceMesh` entities in AutoCAD drawings.... [more](PolyFaceMeshVertex.md) |
| [PolygonMesh](PolygonMesh.md) | This .NET class wraps the `AcDbPolygonMesh` ObjectARX class.The `PolygonMesh` class represents the polygon mesh entity within AutoCAD.A `PolygonMesh... more` |
| [PolygonMeshVertex](PolygonMeshVertex.md) | This .NET class wraps the AcDbPolygonMeshVertex ObjectARX class.The `PolygonMeshVertex` class represents vertices within polygon meshes in AutoCAD. |
| [Polyline](Polyline.md) | This .NET class wraps the `AcDbPolyline` ObjectARX class.`Polyline` is often called a lightweight polyline because of its efficient use... [more](Polyline.md) |
| [Polyline2d](Polyline2d.md) | This .NET class wraps the `AcDb2dPolyline` ObjectARX class.The `Polyline2d` class represents the 2D polyline entity within AutoCAD. |
| [Polyline3d](Polyline3d.md) | This .NET class wraps the `AcDb3dPolyline` ObjectARX class.The `Polyline3d` class represents the 3D polyline entity within AutoCAD. |
| [PolylineVertex3d](PolylineVertex3d.md) | This .NET class wraps the `AcDb3dPolylineVertex` ObjectARX class.The `PolylineVertex3d` class represents the vertices within 3D polylines in AutoCAD. |
| [Profile3d](Profile3d.md) | This wraps the ObjectARX [AcDb3dProfile](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDb3dProfile) class. |
| [PropertiesOverrule](PropertiesOverrule.md) | This .NET class wraps the ObjectARX class [AcDbPropertiesOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbPropertiesOverrule). |
| [ProxyEntity](ProxyEntity.md) | This .NET class wraps the `AcDbProxyEntity` ObjectARX class.This abstract class provides an interface to the description data for the... [more](ProxyEntity.md) |
| [ProxyObject](ProxyObject.md) | This .NET class wraps the `AcDbProxyObject` ObjectARX class.This abstract class provides an interface to the description data for the... [more](ProxyObject.md) |
| [ProxyResurrectionCompletedEventArgs](ProxyResurrectionCompletedEventArgs.md) | This class provides data for the `ProxyResurrectionCompleted` event of the database. |
| [RadialDimension](RadialDimension.md) | This .NET class wraps the `AcDbRadialDimension` ObjectARX class.The `RadialDimension` class represents the radius dimension type in AutoCAD.This dimension... [more](RadialDimension.md) |
| [RadialDimensionLarge](RadialDimensionLarge.md) | This .NET class wraps the `AcDbRadialDimensionLarge` ObjectARX class.This class represents a large radial dimension, also known as a jogged... [more](RadialDimensionLarge.md) |
| [RadiusDiameterConstraint](RadiusDiameterConstraint.md) | This class represents a radius or diameter constraint node in the owning Assoc2dConstraintGroup.It can be applied on one circle(arc)... [more](RadiusDiameterConstraint.md) |
| [RapidRTRenderSettings](RapidRTRenderSettings.md) | Container for all properties relating to the rapid RT renderer. See the base class RenderSettings for more information. |
| [RasterImage](RasterImage.md) | This .NET class wraps the `AcDbRasterImage` ObjectARX class.The `RasterImage` entity (or "image entity") works with the `RasterImageDef` object (or... [more](RasterImage.md) |
| [RasterImageDef](RasterImageDef.md) | This .NET class wraps the `AcDbRasterImageDef` ObjectARX class.The `RasterImageDef` object (or "image definition object") works with the `RasterImage` entity... [more](RasterImageDef.md) |
| [RasterVariables](RasterVariables.md) | This .NET class wraps the `AcDbRasterVariables` ObjectARX class.The `RasterVariables` object carries all drawing-scope persistent variables associated with AutoCAD raster... [more](RasterVariables.md) |
| [Ray](Ray.md) | This .NET class wraps the `AcDbRay` ObjectARX class.The `Ray` class represents the RAY entity type within AutoCAD.A ray... [more](Ray.md) |
| [RegAppTable](RegAppTable.md) | This .NET class wraps the `AcDbRegAppTable` ObjectARX class. |
| [RegAppTableRecord](RegAppTableRecord.md) | This .NET class wraps the `AcDbRegAppTableRecord` ObjectARX class.Objects of this class represent records in the `RegAppTable` (known as the... [more](RegAppTableRecord.md) |
| [Region](Region.md) | This .NET class wraps the `AcDbRegion` ObjectARX class.Objects of this class represent region entities in AutoCAD.An `Region` entity... [more](Region.md) |
| [RenderEnvironment](RenderEnvironment.md) | This .NET class wraps the `AcDbRenderEnvironment` ObjectARX class.This is a container class for environment-related properties, including fog / depth... [more](RenderEnvironment.md) |
| [RenderGlobal](RenderGlobal.md) | This .NET class wraps the `AcDbRenderGlobal` ObjectARX class.Container for all global rendering properties. One and only one of these... [more](RenderGlobal.md) |
| [RenderSettings](RenderSettings.md) | This .NET class wraps the `AcDbRenderSettings` ObjectARX class.This class is a container for all properties relating to a generic... [more](RenderSettings.md) |
| [ResultBuffer](ResultBuffer.md) | This .NET class wraps the `resbuf` ObjectARX struct.Result buffer structure that handles all AutoCAD basic data types. See *ObjectARX... [more](ResultBuffer.md)* |
| [ResultBufferEnumerator](ResultBufferEnumerator.md) | This enumerator walks the linked list of an underlying `resbuf` ObjectARX structure. |
| [RevolvedSurface](RevolvedSurface.md) | This .NET class wraps the `AcDbRevolvedSurface` ObjectARX class.This class represents a revolved surface entity. It provides methods to create... [more](RevolvedSurface.md) |
| [RevolveOptions](RevolveOptions.md) | This .NET class wraps the `AcDbRevolveOptions` ObjectARX class.Utility class for setting options used by `CreateRevolvedSurface()` and `CreateRevolvedSolid()`. These... [more](RevolveOptions.md) |
| [RevolveOptionsBuilder](RevolveOptionsBuilder.md) | This class is used to edit the properties of the `RevolveOptions` class, which is an immutable value type. |
| [RevolveOptionsCheckRevolveCurveOut](RevolveOptionsCheckRevolveCurveOut.md) | This class encapsulates the values output by the `RevolveOptions.CheckRevolveCurve()` method. |
| [RotatedDimension](RotatedDimension.md) | This class wraps the `AcDbRotatedDimension` ObjectARX class.The `RotatedDimension` class represents the dimension type that dimensions the distance between two... [more](RotatedDimension.md) |
| [Section](Section.md) | This .NET class wraps the `AcDbSection` ObjectARX class. It represents the section plane entity in AutoCAD. |
| [SectionManager](SectionManager.md) | This .NET class wraps the `AcDbSectionManager` ObjectARX class.This class is used to manage the section planes in a database.... [more](SectionManager.md) |
| [SectionSettings](SectionSettings.md) | This .NET class wraps the `AcDbSectionSettings` ObjectARX class. This class stores section geometry settings. |
| [SectionSymbol](SectionSymbol.md) | The SectionSymbol class represents the section view symbol entity used by model documentation views in association with a Viewport entity.... [more](SectionSymbol.md) |
| [SectionViewStyle](SectionViewStyle.md) |  |
| [SecurityParameters](SecurityParameters.md) | This .NET class wraps the `SecurityParams` ObjectARX struct.It stores information for security operations requested during DWG file I/O. |
| [SequenceEnd](SequenceEnd.md) | This .NET class wraps the `AcDbSequenceEnd` ObjectARX class.The `SequenceEnd` class represents the SEQEND entity within AutoCAD. Objects of this... [more](SequenceEnd.md) |
| [Shape](Shape.md) | This .NET class wraps the `AcDbShape` ObjectARX class. It represents the SHAPE entity within AutoCAD. |
| [Solid](Solid.md) | This .Net class wraps `AcDbSolid` ObjectARX class.The `Solid` class is the representation for the SOLID entity within AutoCAD. The... [more](Solid.md) |
| [Solid3d](Solid3d.md) |  |
| [SolidBackground](SolidBackground.md) | This .NET class wraps the `AcDbSolidBackground` ObjectARX class. This class represents a solid background. |
| [Spline](Spline.md) | This class implements the AutoCAD SPLINE entity.Objects of the Spline class use an embedded gelib object to maintain the... [more](Spline.md) |
| [SubDMesh](SubDMesh.md) | This .NET class wraps the ObjectARX [AcDbSubDMesh Class](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbSubDMesh). |
| [SubentityGeometry](SubentityGeometry.md) | A simple class that just keeps geometry of a vertex or edge subentity. |
| [SubentityOverrule](SubentityOverrule.md) | This .NET class wraps the ObjectARX class [AcDbSubentityOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbSubentityOverrule). |
| [SubentRef](SubentRef.md) | This wraps the ObjectARX [AcDbSubentRef](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbSubentRef) class |
| [Sun](Sun.md) | This .NET class wraps the `AcDbSun` ObjectARX class.`Sun` class is a container for all properties relating to a sun... [more](Sun.md) |
| [Surface](Surface.md) | This .Net class wraps the ObjectARX class [AcDbSurface](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbSurface). |
| [SurfaceTrimInfo](SurfaceTrimInfo.md) | This wraps the ObjectARX [AcDbSurfaceTrimInfo](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbSurfaceTrimInfo) class. |
| [SweepOptions](SweepOptions.md) | This .NET class wrap the ObjectARX [AcDbSweepOptions](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbSweepOptions) class.Use [SweepOptionsBuilder class](SweepOptionsBuilder.md) to set sweep options. |
| [SweepOptionsBuilder](SweepOptionsBuilder.md) | Allows SweepOptions to be set. |
| [SweptSurface](SweptSurface.md) | This .NET class wraps the `AcDbSweptSurface` ObjectARX class. This class represents a swept surface entity. It provides methods to create... [more](SweptSurface.md) |
| [SymbolTable](SymbolTable.md) | This .NET class wraps the `AcDbSymbolTable` ObjectARX class.`SymbolTable` is the base class for all of the classes used to... [more](SymbolTable.md) |
| [SymbolTableEnumerator](SymbolTableEnumerator.md) | This .NET class wraps the `AcDbSymbolTableIterator` ObjectARX class. This class is a base class for iterator classes that are used... [more](SymbolTableEnumerator.md) |
| [SymbolTableRecord](SymbolTableRecord.md) | This .NET class wraps the `AcDbSymbolTableRecord` ObjectARX class. This is the base class for each type of record corresponding to... [more](SymbolTableRecord.md) |
| [SymbolUtilityServices](SymbolUtilityServices.md) | This .NET class wraps the `Services` ObjectARX class within the `AcDbSymbolUtilities` namespace. |
| [SymmetricConstraint](SymmetricConstraint.md) | This class represents a Symmetric constraint node in the owning Assoc2dConstraintGroup.It can be applied between two same type of... [more](SymmetricConstraint.md) |
| [Table](Table.md) | This .NET class wraps the `AcDbTable` ObjectARX class.`Table` is a planar entity that can be created and placed in... [more](Table.md) |
| [TableContent](TableContent.md) | This .NET class wraps the `AcDbTableContent` ObjectARX class.`TableContent` derives from `AcDbFormattedTableData` and supports formatting of table using table style... [more](TableContent.md) |
| [TableEnumerator](TableEnumerator.md) | This .NET class wraps the `AcDbTableIterator` ObjectARX class. It creates an iterator to traverse table rows, columns, and cells. |
| [TableStyle](TableStyle.md) | This .NET class wraps the `AcDbTableStyle` ObjectARX class.`TableStyle` class objects are used to store the table formatting properties (for... [more](TableStyle.md) |
| [TableTemplate](TableTemplate.md) | This .NET class wraps the `AcDbTableTemplate` ObjectARX class.This class is used to capture, store, and manage templates of AutoCAD... [more](TableTemplate.md) |
| [TangentConstraint](TangentConstraint.md) | This class represents a Tangent constraint node in the owning Assoc2dConstraintGroup.It can be applied between two constrained curve. |
| [TextEditor](TextEditor.md) | This wraps the ObjectARX [AcDbTextEditor](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditor) class. |
| [TextEditorColumn](TextEditorColumn.md) | This wraps the ObjectARX [AcDbTextEditorColumn](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorColumn) class. |
| [TextEditorColumns](TextEditorColumns.md) | This wraps the ObjectARX [AcDbTextEditorColumns](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorColumns) class. |
| [TextEditorCursor](TextEditorCursor.md) | This wraps the ObjectARX [AcDbTextEditorCursor](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorCursor) class. |
| [TextEditorLocation](TextEditorLocation.md) | This wraps the ObjectARX [AcDbTextEditorLocation](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorLocation) class. |
| [TextEditorParagraph](TextEditorParagraph.md) | This wraps the ObjectARX [AcDbTextEditorParagraph](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorParagraph) class. |
| [TextEditorSelection](TextEditorSelection.md) | This wraps the ObjectARX [AcDbTextEditorSelection](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorSelection) class. |
| [TextEditorSelectionbase](TextEditorSelectionbase.md) | This wraps the ObjectARX [AcDbTextEditorSelectionBase](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorSelectionBase) class. |
| [TextEditorWipeout](TextEditorWipeout.md) | This wraps the ObjectARX [AcDbTextEditorWipeout](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorWipeout) class. |
| [TextStyleTable](TextStyleTable.md) | This .NET class wraps the `AcDbTextStyleTable` ObjectARX class. This class is the symbol table for `TextStyleTableRecords` which represent text styles.... [more](TextStyleTable.md) |
| [TextStyleTableRecord](TextStyleTableRecord.md) | This .NET class wraps the `AcDbTextStyleTableRecord` ObjectARX class.Objects of this class represent the records that are found in the... [more](TextStyleTableRecord.md) |
| [ThreePointAngleConstraint](ThreePointAngleConstraint.md) | This class represents an angle constraint node in the owning Assoc2dConstraintGroup.It can be applied between 3 constrained points. |
| [Transaction](Transaction.md) | This .NET class wraps the `AcTransaction` ObjectARX class.Transactions provide a way to extend the boundary of operation on an... [more](Transaction.md) |
| [TransactionManager](TransactionManager.md) | This .NET class wraps the `AcDbTransactionManager` ObjectARX class.There is a single object of class `TransactionManager` created by the ObjectARX... [more](TransactionManager.md) |
| [TransformOverrule](TransformOverrule.md) | This .NET class wraps the ObjectARX class [AcDbTransformOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTransformOverrule). |
| [UcsTable](UcsTable.md) | This .NET class wraps the `AcDbUCSTable` ObjectARX class.This class is the symbol table for `AcDbUCSTableRecord`, which represents stored... [more](UcsTable.md) |
| [UcsTableRecord](UcsTableRecord.md) | This .NET class wraps the `AcDbUCSTableRecord` ObjectARX class.Objects of this class represent records in the `UcsTable`. Each of... [more](UcsTableRecord.md) |
| [UnderlayDefinition](UnderlayDefinition.md) | This .NET class wraps the `AcDbUnderlayDefinition` ObjectARX class.`UnderlayDefinition` is an abstract class that handles the linkage to external underlay... [more](UnderlayDefinition.md) |
| [UnderlayFile](UnderlayFile.md) | This .NET class wraps the `AcDbUnderlayFile` ObjectARX class.This interface is implemented by host applications that wish to support underlays.... [more](UnderlayFile.md) |
| [UnderlayHost](UnderlayHost.md) | This .NET class wraps the `AcDbUnderlayHost` ObjectARX class.This interface is implemented by host applications that wish to support underlays.... [more](UnderlayHost.md) |
| [UnderlayItem](UnderlayItem.md) | This .NET class wraps the `AcDbUnderlayItem` ObjectARX class.This interface is implemented by host applications that wish to support underlays.... [more](UnderlayItem.md) |
| [UnderlayItemCollection](UnderlayItemCollection.md) | This class provides a collection for `UnderlayItem` objects. |
| [UnderlayLayer](UnderlayLayer.md) | This .NET class wraps the [AcUnderlayLayer](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcUnderlayLayer) ObjectARX class.`UnderlayLayer` is an abstract class that represents underlay layers in the drawing.Underlays... [more](UnderlayLayer.md) |
| [UnderlayLayerCollection](UnderlayLayerCollection.md) | This class provides a collection for `UnderlayLayer` objects. |
| [UnderlayReference](UnderlayReference.md) | This .Net class wraps `AcDbUnderlayReference` ObjectARX class.`UnderlayReference` is an abstract class that represents underlays in the drawing. Underlays are... [more](UnderlayReference.md) |
| [UnitsConverter](UnitsConverter.md) | This class implements the `System.ComponentModel.TypeConverter` interface. |
| [Vertex](Vertex.md) | This .NET class wraps the `AcDbVertex` ObjectARX class.The `Vertex` class is the base class for all the vertex types... [more](Vertex.md) |
| [Vertex2d](Vertex2d.md) | This .NET class wraps the `AcDb2dVertex` ObjectARX class.The `2dVertex` class represents the vertices in 2D polylines. It is the... [more](Vertex2d.md) |
| [VertexRef](VertexRef.md) | This wraps the ObjectARX [AcDbVertexRef](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbVertexRef) class |
| [VerticalConstraint](VerticalConstraint.md) | This class represents a Vertical constraint node in the owning Assoc2dConstraintGroup.It can be applied on one constrained line. |
| [ViewBorder](ViewBorder.md) | The ViewBorder class represents the border entity used by model documentation views in association with a Viewport entity. |
| [Viewport](Viewport.md) | This .NET class wraps the `AcDbViewport` ObjectARX class.The `Viewport` class represents the VIEWPORT entity within AutoCAD. |
| [ViewportTable](ViewportTable.md) | This .NET class wraps the `AcDbViewportTable` ObjectARX class.`ViewportTable` is the symbol table for `ViewportTableRecords`, which represent viewport configurations... [more](ViewportTable.md) |
| [ViewportTableRecord](ViewportTableRecord.md) | This .NET class wraps the `AcDbViewportTableRecord` ObjectARX class.Objects of this class represent viewport arrangements when TILEMODE == 1 within... [more](ViewportTableRecord.md) |
| [ViewRepBlockReference](ViewRepBlockReference.md) | The ViewRepBlockReference class represents the AcDbViewRepBlockReference entity used by model documentation views in association with a Viewport entity. |
| [ViewTable](ViewTable.md) | This .NET class wraps the `AcDbViewTable` ObjectARX class.`ViewTable` is the symbol table for `ViewTableRecords`, which represent stored views... [more](ViewTable.md) |
| [ViewTableRecord](ViewTableRecord.md) | This .NET class wraps the `AcDbViewTableRecord` ObjectARX class.Objects of this class represent stored views within AutoCAD. The `ViewTable` object... [more](ViewTableRecord.md) |
| [VisibilityOverrule](VisibilityOverrule.md) | Wraps the ObjectARX [AcDbVisibilityOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbVisibilityOverrule) class. |
| [WblockNoticeEventArgs](WblockNoticeEventArgs.md) | This class provides data for the WblockNotice event of the database. |
| [Wipeout](Wipeout.md) | This .NET class wraps the `AcDbWipeout` ObjectARX class.Objects of the `Wipeout` class are polygonally clipped raster entities that are... [more](Wipeout.md) |
| [Xline](Xline.md) | This .NET class wraps the `AcDbXline` ObjectARX class.The `Xline` class represents the XLINE entity type within AutoCAD. An xline... [more](Xline.md) |
| [Xrecord](Xrecord.md) | This .NET class wraps the `AcDbXrecord` ObjectARX class.The `Xrecord` class is a data storage class that was implemented primarily... [more](Xrecord.md) |
| [XrecordEnumerator](XrecordEnumerator.md) | This is class Autodesk.AutoCAD.DatabaseServices.XrecordEnumerator. |
| [XrefBeginOperationEventArgs](XrefBeginOperationEventArgs.md) | This class provides data for the XrefBeginRestore, XrefBeginAttached and XrefBeginOtherAttached events of the database. |
| [XrefComandeeredEventArgs](XrefComandeeredEventArgs.md) | This class provides data for the XrefComandeered event of the database. |
| [XrefGraph](XrefGraph.md) | This .NET class wraps the `AcDbXrefGraph` ObjectARX class.`XrefGraph` is a derived class for representing xrefs, using the `XrefGraphNode` class... [more](XrefGraph.md) |
| [XrefGraphNode](XrefGraphNode.md) | This .NET class wraps the `AcDbXrefGraphNode` ObjectARX class.`XrefGraph` is a derived class for representing an xref. Each `XrefGraphNode` represents... [more](XrefGraphNode.md) |
| [XrefPreXrefLockFileEventArgs](XrefPreXrefLockFileEventArgs.md) | This class provides data for the XrefPreXrefLockFile event. |
| [XrefRedirectedEventArgs](XrefRedirectedEventArgs.md) | This class provides data for the XrefRedirected event of the database. |
| [XrefSubCommandEventArgs](XrefSubCommandEventArgs.md) | This class provides data for the XrefSubCommand event. |
| [XrefVetoableSubCommandEventArgs](XrefVetoableSubCommandEventArgs.md) | This class provides data for the XrefVetoableSubCommand event. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [AngleConstraint](AngleConstraint.md) | This .NET enum wraps the `AcDbMLeaderStyle::SegmentAngleType` ObjectARX enum.This is an enum of the segment angle types. |
| [AnnotationType](AnnotationType.md) | This .NET class wraps the `AcDbLeader::AnnoType` ObjectARX enum.This enum describes the type of the annotation. |
| [AnnotativeStates](AnnotativeStates.md) | This class determines the state of the annotation (whether it exists or not). |
| [ApplicationLoadReasons](ApplicationLoadReasons.md) | This .NET class wraps the `AcadApp::LoadReasons` ObjectARX enum.That enumerated type contains reasons to demand load an application. |
| [AssocConstraintType](AssocConstraintType.md) | This enum describes dimensional constraint type. |
| [AssocDraggingState](AssocDraggingState.md) | While in the middle of evaluation, the action may inquire the client code whether the evaluation is happening from inside... [more](AssocDraggingState.md) |
| [AssocEvaluationMode](AssocEvaluationMode.md) | At the beginning of AssocActionBody.EvaluateOverride() implementation, the custom code needs to query the mode in which it should evaluate itself.... [more](AssocEvaluationMode.md) |
| [AssocEvaluationPriority](AssocEvaluationPriority.md) | Negative numbers mean that an AssocAction cannot be evaluated at this time, positive numbers mean that the action can now... [more](AssocEvaluationPriority.md) |
| [AssocStatus](AssocStatus.md) | The status of AssocActions and AssocDependencies. In case of an action it relates to the action itself, in case of... [more](AssocStatus.md) |
| [AssocTransformationType](AssocTransformationType.md) | Information about what type of transformation (which AutoCAD command) has been performed with the entities before the actions that have... [more](AssocTransformationType.md) |
| [AttachmentPoint](AttachmentPoint.md) | This .NET class wraps the `AttachmentPoint` ObjectARX enum. It represents the attachment point positions of an MText object. |
| [AuditPass](AuditPass.md) | This .NET class wraps the `AcDbAuditInfo::AuditPass` ObjectARX enumeration, which keeps track of which pass the command is on. |
| [BlockConnectionType](BlockConnectionType.md) | This .NET class wraps the `AcDbMLeaderStyle::BlockConnectionType` ObjectARX enumeration.This enum describes the types of block connection type. |
| [BlockScaling](BlockScaling.md) | This .NET class wraps the `AcDbBlockTableRecord::BlockScaling` ObjectARX enumeration.It is an enum whose values control whether block references associated with... [more](BlockScaling.md) |
| [BooleanOperationType](BooleanOperationType.md) | This .NET class wraps the `AcDb::BoolOperType` ObjectARX enum. |
| [CellAlignment](CellAlignment.md) | This .NET class wraps the `CellAlignment` ObjectARX enum.These values specify how text will be aligned in a table cell and... [more](CellAlignment.md) |
| [CellClass](CellClass.md) | This .NET class wraps the `CellClass` ObjectARX enum.These values define the cell class types. |
| [CellContentLayout](CellContentLayout.md) | This .NET class wraps the `CellContentLayout` ObjectARX enum.These values define the content cell layout options. |
| [CellContentTypes](CellContentTypes.md) | This .NET class wraps the `CellContentType` ObjectARX enum.These values define the content cell types. |
| [CellEdgeMasks](CellEdgeMasks.md) | This .NET class wraps the `CellEdgeMasks` ObjectARX enum.These values specify the cell edge of a table cell. |
| [CellMargins](CellMargins.md) | This .NET class wraps the `CellMargins` ObjectARX enum.These values specify the margin types. |
| [CellOption](CellOption.md) | This .NET class wraps the `CellOption` ObjectARX enum.For internal use only. |
| [CellProperties](CellProperties.md) | This .NET class wraps the `CellProperty` ObjectARX enum.These values specify the cell properties. |
| [CellStates](CellStates.md) | This .NET class wraps the `CellState` ObjectARX enum.These values specify the various states of the data in a cell. |
| [CellType](CellType.md) | This .NET class wraps the `AcDbDataCell::CellType` ObjectARX enum.These values specify the data types that can be represented by an `DataCell... more` |
| [ClipBoundaryType](ClipBoundaryType.md) | This .NET class wraps the AcDbRasterImage::ClipBoundaryType ObjectARX ebum. |
| [CollisionType](CollisionType.md) | This .NET class wraps the `AcDbEntity::collisionType` ObjectARX enum. |
| [ColumnType](ColumnType.md) | This .NET enum wraps the `AcDbMText::ColumnType` ObjectARX enum.It defines the types of columns. |
| [ConstrainType](ConstrainType.md) | This .NET class wraps the `AcDbHelix::ConstrainType` ObjectARX enum. A constraint is used to make a variable constant. When using the height... [more](ConstrainType.md) |
| [ContentType](ContentType.md) | This .NET class wraps the `AcDbMLeaderStyle::ContentType` ObjectARX enum. This enum describes the types of content type for MLeader. |
| [DataLinkGetSourceContext](DataLinkGetSourceContext.md) | Describes where the data link source is contexted. |
| [DataLinkOption](DataLinkOption.md) | This .NET class wraps the `DataLinkOption` ObjectARX class.It provides options for data links. |
| [DataType](DataType.md) | This .NET class wraps the `DataType` ObjectARX class. |
| [DeepCloneType](DeepCloneType.md) | This .NET class wraps the `AcDb::DeepCloneType` ObjectARX enum.It defines the types of deep cloning. |
| [DefaultLightingType](DefaultLightingType.md) | This .NET enum wraps the `AcGiViewportTraits.DefaultLightingType`ObjectARX enum.Enumerates the types of default lights available for viewports and full renders. One... [more](DefaultLightingType.md) |
| [DetailSymbolBoundaryType](DetailSymbolBoundaryType.md) | An enum defining the type of the detail symbol boundary. |
| [DetailSymbolOverriddenProperty](DetailSymbolOverriddenProperty.md) | An enum to indicate which property of the style is overridden. |
| [DetailViewIdentifierPlacement](DetailViewIdentifierPlacement.md) | The type of detail view identifier placement. |
| [DetailViewModelEdge](DetailViewModelEdge.md) | The type of the detail view model edge. |
| [DimArrowFlag](DimArrowFlag.md) | This .NET class wraps the `AcDb::DimArrowFlags` ObjectARX enum. |
| [DimensionCenterMarkType](DimensionCenterMarkType.md) | Describes the type of dimension center mark. |
| [DragStatus](DragStatus.md) | This .NET class wraps the `AcDb::DragStat` ObjectARX enum.It provides status values concerning a drag operation. |
| [DrawLeaderOrderType](DrawLeaderOrderType.md) | This .NET class wraps the `AcDbMLeaderStyle::DrawLeaderOrderType` ObjectARX enum.This enum describes the types of the order of creating MLeader object's... [more](DrawLeaderOrderType.md) |
| [DrawMLeaderOrderType](DrawMLeaderOrderType.md) | This .NET class wraps the `AcDbMLeaderStyle::DrawMLeaderOrderType` ObjectARX class.This enum describes the types of the order of creating MLeader object.... [more](DrawMLeaderOrderType.md) |
| [DuplicateRecordCloning](DuplicateRecordCloning.md) | This .NET class wraps the `DuplicateRecordCloning` ObjectARX enum. |
| [DwgVersion](DwgVersion.md) | This .NET class wraps the `AcDb::AcDbDwgVersion` ObjectARX enum.It contains values for the DWG versions. |
| [DxfCode](DxfCode.md) | This .NET class wraps the `AcDb::DxfCode` ObjectARX enum.This enumerated type contains all the primary DXF group code values.Ranges... [more](DxfCode.md) |
| [DynamicBlockReferencePropertyUnitsType](DynamicBlockReferencePropertyUnitsType.md) | This .NET class wraps the `AcDbDynBlockReferenceProperty::UnitsType` ObjectARX enum.Describes the units (if any) of the property. Clients can use this... [more](DynamicBlockReferencePropertyUnitsType.md) |
| [EndCap](EndCap.md) | This .NET class wraps the `AcDb::EndCaps` ObjectARX enum. |
| [FieldCodeFlags](FieldCodeFlags.md) | This .NET class wraps the `AcDbField::FieldCodeFlag` ObjectARX enum. It represents the field code flags. |
| [FieldEvaluationContext](FieldEvaluationContext.md) | This .NET enum wraps the `AcDbField::EvalContext` ObjectARX enum. These values specify the context in which the field is evaluated. |
| [FieldEvaluationOptions](FieldEvaluationOptions.md) | This .NET enum wraps the `AcDbField::EvalOption` ObjectARX enum. These values specify the evaluation option for the field. |
| [FieldEvaluationStatus](FieldEvaluationStatus.md) | This .NET enum wraps the `AcDbField::EvalStatus` ObjectARX enum. These values specify the evaluation status of the field. |
| [FieldFilingOptions](FieldFilingOptions.md) | This .NET enum wraps the `AcDbField::FilingOption` ObjectARX enum. This value specifies the filing option set by the field evaluators. |
| [FieldState](FieldState.md) | This .NET enum wraps the `AcDbField::State` ObjectARX enum. These values specify the state of the field. |
| [FileOpenMode](FileOpenMode.md) | This .NET enum wraps the `AcDbDatabase::OpenMode` ObjectARX enum.This enumerated type provides the mode values used to specify how a database... [more](FileOpenMode.md) |
| [FilerType](FilerType.md) | This .NET class wraps the `FilerType` ObjectARX enum. This enum defines the types of filers. |
| [FilletTrimMode](FilletTrimMode.md) | This wraps the ObjectARX [AcDb::FilletTrimMode](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDb__FilletTrimMode) enum. |
| [FindFileHint](FindFileHint.md) | This .NET class wraps the `AcDbHostApplicationServices::FindFileHint` ObjectARX enum. |
| [FlowDirection](FlowDirection.md) | This .NET class wraps the `AcDbMText::FlowDirection` ObjectARX class. |
| [FormatOption](FormatOption.md) | This .NET class wraps the `FormatOption` ObjectARX class.For internal use only. |
| [FrameSetting](FrameSetting.md) | This .NET class wraps the `AcDbRasterVariables::FrameSettings` ObjectARX class. |
| [GeoCSProjectionCode](GeoCSProjectionCode.md) | This is record Autodesk.AutoCAD.DatabaseServices.GeoCSProjectionCode. |
| [GeoCSType](GeoCSType.md) | This is record Autodesk.AutoCAD.DatabaseServices.GeoCSType. |
| [GeoCSUnit](GeoCSUnit.md) | This is record Autodesk.AutoCAD.DatabaseServices.GeoCSUnit. |
| [GradientPatternType](GradientPatternType.md) | This .NET class wraps the `AcDbHatch::GradientPatternType` ObjectARX enum.Values in this enum indicate the source of the gradient pattern. |
| [GraphicsMetafileType](GraphicsMetafileType.md) | This .NET class wraps the `AcDbProxyEntity::GraphicsMetafileType` ObjectARX enum. |
| [GridLineStyle](GridLineStyle.md) | This .NET class wraps the `AcDb::GridLineStyle` ObjectARX enum. |
| [GridLineType](GridLineType.md) | This .NET class wraps the `AcDb::GridLineType` ObjectARX enum. These values describe the grid lines of a table. |
| [GridProperties](GridProperties.md) | This .NET class wraps the `AcDb::GridProperty` ObjectARX enum. These values describe the grid lines of a table. |
| [GripStatus](GripStatus.md) | This .NET class wraps the `AcDb::GripStat` ObjectARX enum.This enumeration provides status values concerning a grip operation. |
| [GsMarkType](GsMarkType.md) | This .NET class wraps the `AcDbMLeader::gsMarkType` ObjectARX enum. |
| [HatchEdgeType](HatchEdgeType.md) | This .NET class wraps the `AcDbHatch::HatchEdgeType` ObjectARX enum.The `HatchEdgeType` enumeration lists the geometry types used in hatch boundary edges.... [more](HatchEdgeType.md) |
| [HatchLoopTypes](HatchLoopTypes.md) | This .NET class wraps the `AcDbHatch::HatchLoopType` ObjectARX enum.The `HatchLoopTypes` enumeration is used to define the different types of bounding... [more](HatchLoopTypes.md) |
| [HatchObjectType](HatchObjectType.md) | This .NET class wraps the `AcDbHatch::HatchObjectType` ObjectARX enum.Values in this enum describe the type of a hatch object. |
| [HatchPatternType](HatchPatternType.md) | This .NET class wraps the `AcDbHatch::HatchPatternType` ObjectARX class.AutoCAD hatch pattern types: User-defined, Predefined, and Custom. For more detailed information about... [more](HatchPatternType.md) |
| [HatchStyle](HatchStyle.md) | This .NET class wraps the `AcDbHatch::HatchStyle` ObjectARX enum.AutoCAD currently supports three hatch styles, which are Normal, Outer, and Ignore.... [more](HatchStyle.md) |
| [ImageDisplayOptions](ImageDisplayOptions.md) | This .NET class wraps the `AcDbRasterImage::ImageDisplayOpt` ObjectARX enum.The `ImageDisplayOptions` types specify display options. |
| [ImageQuality](ImageQuality.md) | This .NET class wraps the `AcDbRasterVariables::ImageQuality` ObjectARX enum. |
| [ImplicitPointType](ImplicitPointType.md) | The type of a constrained implicit point. |
| [IndexCreation](IndexCreation.md) | This .NET enum wraps the `AcDb::IndexCreation` ObjectARX enumeration.This enum supports the INDEXCTL header variable. Fields are bit-coded and can... [more](IndexCreation.md) |
| [Intersect](Intersect.md) | This .NET class wraps the `AcDb::Intersect` ObjectARX class. |
| [JoinStyle](JoinStyle.md) | This .NET class wraps the `AcDb::JoinStyle` ObjectARX class.This enum describes the styles of join. |
| [LampColorPreset](LampColorPreset.md) | This .NET class wraps the `AcDbLight::LampColorPreset` ObjectARX enum. |
| [LampColorType](LampColorType.md) | This .NET class wraps the `AcDbLight::LampColorType` ObjectARX class. |
| [LayerEvaluation](LayerEvaluation.md) | This .NET enum wraps the ObjectARX `AcDb::LayerEvaluation` enumeration.This enum supports the new API exposure of the LAYEREVAL header variable.... [more](LayerEvaluation.md) |
| [LayerStateMasks](LayerStateMasks.md) | This .NET class wraps the `AcDbLayerStateManager::LayerStateMask` ObjectARX class.The `LayerStateMasks` enumeration defines the bits used to specify the layer attributes.... [more](LayerStateMasks.md) |
| [LeaderDirectionType](LeaderDirectionType.md) | This .NET class wraps the `AcDbMLeaderStyle::LeaderDirectionType` ObjectARX enum.This enum is the leader direction type. |
| [LeaderType](LeaderType.md) | This .NET class wraps the `AcDbMLeaderStyle::LeaderType` ObjectARX enum.This enum describes the types of the type of leaderline. |
| [LightingUnits](LightingUnits.md) | This .NET enum wraps the ObjectARX `AcDb.LightingUnits` enum.Accesses the lighting units for a drawing. |
| [LineSpacingStyle](LineSpacingStyle.md) | This .NET class wraps the `AcDb::LineSpacingStyle` ObjectARX enum.The `LineSpacingStyle` values are used by the `MText` property `LineSpacingStyle` to select the... [more](LineSpacingStyle.md) |
| [LineWeight](LineWeight.md) | This .NET class wraps the `AcDb::LineWeight` ObjectARX enumerated type.This enumerated type provides the line weight (thickness) values used to... [more](LineWeight.md) |
| [LoftOptionsNormalOption](LoftOptionsNormalOption.md) | This .NET class wraps the `AcDbLoftOptions::NormalOption` ObjectARX enum.It is an enumerated type for specifying plane normal lofting. |
| [LongTransactionType](LongTransactionType.md) | This wraps the ObjectARX AcDb::LongTransactionType class |
| [MaintenanceReleaseVersion](MaintenanceReleaseVersion.md) | This .NET class wraps the `AcDb::MaintenanceReleaseVersion` ObjectARX enumerated type.This is an entity containing information about the release versions. |
| [MeasurementValue](MeasurementValue.md) | This .NET class wraps the `AcDb::MeasurementValue` ObjectARX class. |
| [MergeCellStyleOption](MergeCellStyleOption.md) | This .NET class wraps the `MergeCellStyleOption` ObjectARX enum.It contains options for merging cell styles. |
| [MlineJustification](MlineJustification.md) | This .NET class wraps the `Mline::Justification` ObjectARX enum.This enum defines the type of justifications an mline can have. |
| [ModelDocViewLabelAlignmentType](ModelDocViewLabelAlignmentType.md) | The type of alignment for the section view label text. |
| [ModelDocViewLabelAttachmentPoint](ModelDocViewLabelAttachmentPoint.md) | The type of attachment for the model documentation view label text. |
| [ModelerFlavor](ModelerFlavor.md) | This .NET class wraps the `AcDbHostApplicationServices::ModelerFlavor` ObjectARX enum.It enumerates the possible levels of geometric modeler support available from the... [more](ModelerFlavor.md) |
| [MoveType](MoveType.md) | This .NET class wraps the `AcDbMLeader::MoveType` ObjectARX enum.It describes the way in which MLeaders can be moved. |
| [MTextFragmentCallbackStatus](MTextFragmentCallbackStatus.md) | This enumeration is used to return the result of an `MTextFragmentCallback` callback function. |
| [NewLayerNotification](NewLayerNotification.md) | This .NET enum wraps the `AcDb::NewLayerNotification` ObjectARX enumeration.This enum supports the LAYERNOTIFY header variable. Fields are bit-coded and can... [more](NewLayerNotification.md) |
| [ObjectSnapModes](ObjectSnapModes.md) | This .NET class wraps the `AcDb::OsnapMode` ObjectARX enum.It describes the way objects can snap. |
| [OpenMode](OpenMode.md) | This .NET class wraps the `AcDb::OpenMode` ObjectARX enum.This enumerated type provides the mode values used to specify how a... [more](OpenMode.md) |
| [OrthographicView](OrthographicView.md) | This .NET class wraps the `AcDb::OrthographicView` ObjectARX enum. |
| [PaperOrientationStates](PaperOrientationStates.md) | An enum which retrieves the current value of the paper orientation property on an annotative object. |
| [ParseOption](ParseOption.md) | This .NET class wraps the `AcValue::ParseOption` ObjectARX enum.This enumeration describes the parsing options for the value. |
| [PasswordOptions](PasswordOptions.md) | This .NET class wraps the `AcDbHostApplicationServices::PasswordOptions` ObjectARX enum. |
| [PathOption](PathOption.md) | This .NET class wraps the `AcDb::PathOption` ObjectARX class.It represents path options. |
| [PhysicalIntensityMethod](PhysicalIntensityMethod.md) | This .NET class wraps the `AcDbLight::PhysicalIntensityMethod` ObjectARX enum. |
| [Planarity](Planarity.md) | This .NET class wraps the `AcDb::Planarity` ObjectARX enum. |
| [PlotPaperUnit](PlotPaperUnit.md) | This .NET class wraps the `AcDbPlotSettings::PlotPaperUnits` ObjectARX enum. |
| [PlotRotation](PlotRotation.md) | This .NET class wraps the `AcDb::PlotRotation` ObjectARX class. |
| [PlotSettingsShadePlotType](PlotSettingsShadePlotType.md) | This .NET class wraps the `AcDbPlotSettings::ShadePlotType` ObjectARX enum.This enumerated type defines the shade plot mode of the current `PlotSettings... more` |
| [PlotStyleNameType](PlotStyleNameType.md) | This .NET class wraps the AcDb::PlotStyleNameType ObjectARX enum. |
| [PlotType](PlotType.md) | This .NET class wraps the `PlotType` ObjectARX class. It specifies the type of plot generated. |
| [PointCloudCropType](PointCloudCropType.md) | Defines the crop type. The crop type is the shape of the cropping region. |
| [PointCloudDispOptionOutOfRange](PointCloudDispOptionOutOfRange.md) | Defines the display options for the points which are out of intensity/elevation range. |
| [PointCloudItemType](PointCloudItemType.md) | Describes the type of point cloud item. |
| [PointCloudProperty](PointCloudProperty.md) | Defines the properties of point cloud data. |
| [PointCloudPropertyState](PointCloudPropertyState.md) | Defines the current state of supported properties in the point cloud data. |
| [PointCloudStylizationType](PointCloudStylizationType.md) | Defines colorization mode of the point cloud. |
| [Poly2dType](Poly2dType.md) | This .NET class wraps the `AcDb::Poly2dType` ObjectARX enum. |
| [Poly3dType](Poly3dType.md) | This .NET class wraps the `AcDb::Poly3dType` ObjectARX enum. |
| [PolyMeshType](PolyMeshType.md) | This .NET class wraps the `AcDb::PolyMeshType` ObjectARX enum. |
| [RapidRTRenderTarget](RapidRTRenderTarget.md) | This is record RapidRTRenderSettings::RenderTarget. |
| [RigidSetTypeInfo](RigidSetTypeInfo.md) | Rigid set type. |
| [RotationAngle](RotationAngle.md) | This .NET class wraps the `AcDb::RotationAngle` ObjectARX enum.It specifies the text rotation angle within table cells. |
| [RowType](RowType.md) | This .NET enum wraps the `AcDb::RowType` ObjectARX enum. This value represents all row types for a table. |
| [SaveType](SaveType.md) | This .NET enum wraps the `AcDb::SaveType` ObjectARX enum. |
| [SectionGeneration](SectionGeneration.md) | This .NET class wraps the `AcDbSectionSettings::Generation` ObjectARX enum.Generation flags to control section creation. There are two groups of flags: source... [more](SectionGeneration.md) |
| [SectionGeometry](SectionGeometry.md) | This .NET enum wraps the `AcDbSectionSettings::Geometry` ObjectARX enum. It gives options for section generation. This enum is used to get... [more](SectionGeometry.md) |
| [SectionHeight](SectionHeight.md) | This .NET class wraps the `AcDbSection::Height` ObjectARX enum.It gives the height of the section plane above or below the... [more](SectionHeight.md) |
| [SectionState](SectionState.md) | This .NET class wraps the `AcDbSection::State` ObjectARX class. It gives the type of section plane. |
| [SectionSubItem](SectionSubItem.md) | This .NET class wraps the `AcDbSection::SubItem` ObjectARX class.It gives the hit flags for section plane. This enum value is... [more](SectionSubItem.md) |
| [SectionType](SectionType.md) | This .NET enum wraps the `AcDbSectionSettings::SectionType` ObjectARX enum.It gives options for section generation. This enum is used to get... [more](SectionType.md) |
| [SectionViewArrowDirection](SectionViewArrowDirection.md) | The type defining section view symbol arrowhead direction. |
| [SectionViewIdentifierPosition](SectionViewIdentifierPosition.md) | The type of identifier positioning. |
| [SecurityActions](SecurityActions.md) | This enumeration encapsulates a corresponding ObjectARX enum that is used by the `SecurityParams` ObjectARX struct. `SecurityParams` stores information for security... [more](SecurityActions.md) |
| [SecurityAlgorithm](SecurityAlgorithm.md) | This enumeration lists the available security algorithms for use in AutoCAD drawings. |
| [SegmentType](SegmentType.md) | This .NET class wraps the `AcDbPolyline::SegType` ObjectARX class. This enumeration identifies the different types of line segments that can make... [more](SegmentType.md) |
| [SelectType](SelectType.md) | This .NET class wraps the `AcDb::SelectType` ObjectARX class. It gives the selection type for a table cell. |
| [ShadePlotResLevel](ShadePlotResLevel.md) | This .NET class wraps the `AcDbPlotSettings::ShadePlotResLevel` ObjectARX class.This enumerated type defines the shade plot resolution level of the current... [more](ShadePlotResLevel.md) |
| [ShadePlotType](ShadePlotType.md) | This .NET class wraps the `AcDbViewport::ShadePlotType` ObjectARX class. This enumerated type defines the shade plot mode of the current viewport.... [more](ShadePlotType.md) |
| [SourceType](SourceType.md) | The type of the source of the data for the model documentation view. |
| [SplineType](SplineType.md) | This wraps AcDbSpline::SplineType enumeration. |
| [StandardScaleType](StandardScaleType.md) | This .NET class wraps the `AcDbPlotSettings::stdScaleType` ObjectARX class.The `stdScaleType` property stores the "standard" print scale selection, including scale-to-fit, for... [more](StandardScaleType.md) |
| [StdScaleType](StdScaleType.md) | This .NET enum wraps `AcDbPlotSettings::stdScaleType>` ObjectARX enum.The `stdScaleType` property stores the "standard" print scale selection, including scale-to-fit, for the... [more](StdScaleType.md) |
| [SubentityType](SubentityType.md) | This .NET enum wraps the `AcDb::SubentType` ObjectARX enum.An entity can be composed of many graphic subentities, such as arcs, lines,... [more](SubentityType.md) |
| [SweepOptionsAlignOption](SweepOptionsAlignOption.md) | This .NET class wraps the `AcDbSweepOptions::AlignOption` ObjectARX enum.Enumerates the alignment options for swept objects. |
| [TableBreakFlowDirection](TableBreakFlowDirection.md) | This .NET class wraps the `AcDb::TableBreakFlowDirection` ObjectARX class. It gives the table breaking flow direction options. |
| [TableBreakOptions](TableBreakOptions.md) | This .NET class wraps the `AcDb::TableBreakOptions` ObjectARX class. It gives the table break options. |
| [TableCellType](TableCellType.md) | This enumeration defines the types of cells in a table. |
| [TableCopyOptions](TableCopyOptions.md) | This .NET enum wraps `AcDb::TableCopyOption` ObjectARX enum. It gives the table copy options. |
| [TableEnumeratorOption](TableEnumeratorOption.md) | This .NET class wraps the `AcDb::TableIteratorOption` ObjectARX class. It gives the table iterator options. |
| [TableFillOptions](TableFillOptions.md) | This .NET enum wraps `AcDb::TableFillOption` ObjectARX enum. It gives the table fill options. |
| [TableHitTestType](TableHitTestType.md) | This enumeration lists the possible results of a Table hit test. |
| [TableStyleFlags](TableStyleFlags.md) | This .NET class wraps the `AcDb::TableStyleFlags` ObjectARX class.For internal use only. |
| [TableStyleOverride](TableStyleOverride.md) | This .NET class wraps the `AcDbTable::TableStyleOverrides` ObjectARX class. It enumerates the table style overrides for a table object. |
| [TextAlignment](TextAlignment.md) | This is record Autodesk.AutoCAD.DatabaseServices.TextAlignment. |
| [TextAlignmentType](TextAlignmentType.md) | This .NET enum wraps the `AcDbMLeaderStyle::TextAlignmentType` ObjectARX enum. This enum describes the types of text alignment type. |
| [TextAngleType](TextAngleType.md) | This .NET class wraps the `AcDbMLeaderStyle::TextAngleType` ObjectARX class.This enum describes the types of text angle type. |
| [TextAttachmentDirection](TextAttachmentDirection.md) | This .NET enum wraps the ObjectARX enum [AcDbMLeaderStyle::TextAttachmentDirection](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbMLeaderStyle__TextAttachmentDirection). |
| [TextAttachmentType](TextAttachmentType.md) | This .NET class wraps the [AcDbMLeaderStyle::TextAttachmentType](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbMLeaderStyle__TextAttachmentType) ObjectARX enum.This enum describes the types of text attachment type. |
| [TextHorizontalMode](TextHorizontalMode.md) | This .NET enum wraps the `AcDb::TextHorzMode` ObjectARX enum. This enum gives the horizontal mode of the text. |
| [TextVerticalMode](TextVerticalMode.md) | This .NET class wraps the `AcDb::TextVertMode` ObjectARX class.It gives the vertical modes of the text.If vertical mode is... [more](TextVerticalMode.md) |
| [UnderlayLayerState](UnderlayLayerState.md) | State of underlay layer, whether it's enabled or disabled. |
| [Unit](Unit.md) | This .NET class wraps the `AcDbRasterImageDef::Units` ObjectARX class. It gives the real-world unit representing one AutoCAD drawing unit. |
| [UnitsValue](UnitsValue.md) | This .NET class wraps `AcDb::UnitsValue` ObjectARX class. It indicates the type of units of length measure used by the drawing. |
| [UnitType](UnitType.md) | This .NET class wraps the `AcValue::UnitType` ObjectARX class. |
| [UpdateDirection](UpdateDirection.md) | This .NET enum wraps `AcDb::UpdateDirection` ObjectARX enum. It gives the enumerations for updating the data source and target data. |
| [UpdateOption](UpdateOption.md) | This .NET enum wraps `AcDb::UpdateOption` ObjectARX enum. It gives the options for updating adapters. |
| [Vertex2dType](Vertex2dType.md) | This .NET enum wraps the `AcDb::Vertex2dType` ObjectARX enum.It lists the type of vertex 2D polylines. |
| [Vertex3dType](Vertex3dType.md) | This .NET class wraps the `AcDb::Vertex3dType` ObjectARX class.It lists the type of vertex 3D polylines. |
| [ViewStyleType](ViewStyleType.md) | The type of the view style. |
| [Visibility](Visibility.md) | This .NET class wraps the `AcDb::Visibility` ObjectARX class. |
| [XrefNotificationStatus](XrefNotificationStatus.md) | This .NET class wraps the `AcDb::XrefNotificationStatus` ObjectARX class.`XrefNotificationStatus` defines statuses for xref resolution notifications. |
| [XrefOperation](XrefOperation.md) | This class enumerates the XREF subcommands. |
| [XrefStatus](XrefStatus.md) | This .NET enum wraps the `AcDb::XrefStatus` ObjectARX enum. |

### Interfaces

| Interface | Description |
| --- | --- |
| [ITextEditorSelectable](ITextEditorSelectable.md) | This wraps the ObjectARX [ITextEditorSelectable](ITextEditorSelectable.md) interface. |

### Structures

| Structure | Description |
| --- | --- |
| [CustomScale](CustomScale.md) | This class encapsulates the numerator and denominator values that define a custom print scale. |
| [DatabaseSummaryInfo](DatabaseSummaryInfo.md) | This .NET class wraps the [AcDbDatabaseSummaryInfo](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbDatabaseSummaryInfo) ObjectARX class.That class is a pure virtual class for encapsulating a set of character... [more](DatabaseSummaryInfo.md) |
| [DBDictionaryEntry](DBDictionaryEntry.md) | This lightweight class represents an entry in a DatabaseServices.DBDictionary object. It contains the key and object ID of the entry,... [more](DBDictionaryEntry.md) |
| [DBObjectReference](DBObjectReference.md) | This class contains an object's ID and the DXF group code that represents the object's type. |
| [DecomposeForSaveReplacementRecord](DecomposeForSaveReplacementRecord.md) | This class encapsulates the three output parameters used by the `Object.decomposeForSave()` ObjectARX function. These values represent the replacement object if... [more](DecomposeForSaveReplacementRecord.md) |
| [Extents2d](Extents2d.md) | This class encapsulates values of simple 2D extents used in layouts and plot settings. |
| [Extents3d](Extents3d.md) | This .NET class wraps the `AcDbExtents` ObjectARX class.It class was designed to be used with the `GetSubentityGeometricExtents()` function of... [more](Extents3d.md) |
| [FieldEvaluationResult](FieldEvaluationResult.md) | This is class Autodesk.AutoCAD.DatabaseServices.FieldEvaluationResult. |
| [FieldEvaluationStatusResult](FieldEvaluationStatusResult.md) | This class is used to return the codes that describe the results of a field evaluation. These results are the... [more](FieldEvaluationStatusResult.md) |
| [FitData](FitData.md) | This class encapsulates the data returned by the `Spline.getFitData()` ObjectARX function.If the spline has fit data, then this struct... [more](FitData.md) |
| [Font](Font.md) | This structure represent the font information needed in the text editor. When the user sets the font, the editor needs... [more](Font.md) |
| [FullDwgVersion](FullDwgVersion.md) | This class encapsulates major and minor DWG versions. |
| [FullSubentityPath](FullSubentityPath.md) | This .NET class wraps the `AcDbFullSubentPath` ObjectARX class.This class is used for uniquely identifying a subentity within a particular... [more](FullSubentityPath.md) |
| [GradientColor](GradientColor.md) | This class is a container for the gradient colors used by the `Hatch` object |
| [GridPropertyParameter](GridPropertyParameter.md) | This .NET class wraps the `AcGridProp` ObjectARX struct, which stores grid line properties.. |
| [Handle](Handle.md) | This .NET class wraps the `AcDbHandle` ObjectARX class.The `Handle` class is the ObjectARX class designed to encapsulate the 64-bit... [more](Handle.md) |
| [IdPair](IdPair.md) | This .NET class wraps the `AcDbIdPair` ObjectARX class.`IdPair` is the element class for `IdMapping`, which is used in... [more](IdPair.md) |
| [ItemLocator](ItemLocator.md) | ItemLocator wraps the ObjectARX class [AcDbItemLocator](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbItemLocator).ItemLocator represents spatial index of an item in a 3D array, that is, an... [more](ItemLocator.md) |
| [MeshDataCollection](MeshDataCollection.md) | MeshDataCollection is the output of the SubDMesh.GetObjectMesh() method. It is the mesh representation that contains the following mesh data:Point3dCollection... [more](MeshDataCollection.md) |
| [MeshFaceterData](MeshFaceterData.md) | Faceter settings to be used with the [SubDMesh.GetObjectMesh Method](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-Autodesk_AutoCAD_DatabaseServices_SubDMesh_GetObjectMesh_DBObject_MeshFaceterData.html). |
| [MeshPointMaps](MeshPointMaps.md) | This class acts as a wrapper for a GeoMesh. |
| [MlineStyleElement](MlineStyleElement.md) | This class encapsulates the color, offset, and linetype ID values that define an element in the ACAD\_MLINESTYLE dictionary. |
| [NurbsData](NurbsData.md) | Replaces any existing spline data with the data passed in via NurbsData parameters.If the spline is not periodic, the... [more](NurbsData.md) |
| [ObjectId](ObjectId.md) | This .NET struct wraps the `AcDbObjectId` ObjectARX class.Since the Release of AutoCAD R13, there has been a mechanism for... [more](ObjectId.md) |
| [PatternDefinition](PatternDefinition.md) | This class encapsulates the data returned by the `Hatch.getPatternDefinitionAt()` ObjectARX function.That function gets the pattern definition line data from... [more](PatternDefinition.md) |
| [PCAdsName](PCAdsName.md) | This is record Autodesk.AutoCAD.DatabaseServices.PCAdsName. |
| [PlotStyleDescriptor](PlotStyleDescriptor.md) | This class encapsulates a `PlotStyleNameType` ObjectARX enum value, and the object ID of the associated plot style name dictionary entry.... [more](PlotStyleDescriptor.md) |
| [Rectangle3d](Rectangle3d.md) | This .NET class loosely wraps the `CRectangle3d` ObjectARX class.This class provides a container for the points that define a... [more](Rectangle3d.md) |
| [RegionAreaProperties](RegionAreaProperties.md) | This class encapsulates the data returned by the AcDbRegion::getAreaProp()ObjectARX function. |
| [SectionHitTestInfo](SectionHitTestInfo.md) | This class is a container for the hit test information returned by DatabaseServices.Section.HitTest()> . |
| [Solid3dMassProperties](Solid3dMassProperties.md) | This class encapsulates the data returned by the `3dSolid.getMassProp()`ObjectARX function.This is used for getting the volume properties of... [more](Solid3dMassProperties.md) |
| [TableHitTestInfo](TableHitTestInfo.md) | This class encapsulates the data returned in the output parameters of the `Table.hitTest()` ObjectARX function. It performs a hit test... [more](TableHitTestInfo.md) |
| [TextEditorParagraphTab](TextEditorParagraphTab.md) | This wraps the ObjectARX [AcDbTextEditorParagraphTab](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorParagraphTab) class. |
| [TextEditorStack](TextEditorStack.md) | This wraps the ObjectARX [AcDbTextEditorStack](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcDbTextEditorStack) class. |
| [TypedValue](TypedValue.md) | This value type may contain objects of various types. The type of the value is indicated by this object's `TypeCode... more` |
| [UnmanagedPointCloudColorSchemeCollectionReactor](UnmanagedPointCloudColorSchemeCollectionReactor.md) | This is record Autodesk.AutoCAD.DatabaseServices.UnmanagedPointCloudColorSchemeCollectionReactor. |
| [XrefObjectId](XrefObjectId.md) | This .NET class wraps the AcDbXrefObjectId ObjectARX class.The purpose of `XrefObjectId` is to provide a convenient way to refer... [more](XrefObjectId.md) |
